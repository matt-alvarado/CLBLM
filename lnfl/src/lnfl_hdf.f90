!-------------------------------------------------------------------------------
! lnfl_hdf.f90
!
! Reader for HITRANonline "HDF5" line exports (one compound dataset, /lbl).
!
! LNFL's fixed-form code calls the external routines at the end of this file:
!
!   HDFOPN (FNAME,VMIN,IPR,IERR)  open FNAME, check members, find first row
!                                 with nu >= VMIN
!   HDFNXT (REC,IROW,IEND)        next par_line (160 characters) of a molecule
!                                 with HITRAN ID 1..47, with its row (1-based)
!   HDFGET (IROW,VALS)            per-row values used for extra broadening and
!                                 line coupling (see HDF_VALNAME); NaN = absent
!   HDFSUM (IPR)                  write the reader summary to TAPE6
!
! Members are selected by name, so the column order and column set of a
! user-defined HITRANonline profile do not matter. Only par_line, molec_id and
! nu are required; any optional member that is missing reads as NaN.
!-------------------------------------------------------------------------------
module lnfl_hdf_mod

   use hdf5
   use iso_c_binding
   use, intrinsic :: ieee_arithmetic, only: ieee_value, ieee_quiet_nan

   implicit none
   private

   integer, parameter :: dp = kind(1.d0)

   ! rows held in memory at a time
   integer, parameter :: NB = 8192

   ! molecules beyond this HITRAN ID are skipped
   integer, parameter, public :: HDF_MOLMAX = 47

   ! optional per-row values returned by HDFGET, in this order
   integer, parameter, public :: HDF_NVAL = 28
   integer, parameter, public :: &
        IV_GSELF = 1, IV_NSELF = 2, IV_DSELF = 3, &
        IV_GH2O  = 4, IV_NH2O  = 5, &
        IV_GCO2  = 6, IV_NCO2  = 7, IV_DCO2  = 8, &
        IV_YAIR  = 9, IV_NYSDV = 10, IV_YSDV = 11, &
        IV_LMFLG = 12, IV_LMAIR = 13, IV_LMSLF = 21
   ! 12: lm_flag; 13-20: lm_air_{Y,G}_{200,250,296,340}; 21-28: lm_self_...
   ! (line-coupling table copied from an AER line file by par2hdf.py)
   character(len=24), parameter, public :: HDF_VALNAME(HDF_NVAL) = [ &
        'gamma_self              ', 'n_self                  ', &
        'delta_self              ', 'gamma_H2O               ', &
        'n_H2O                   ', 'gamma_CO2               ', &
        'n_CO2                   ', 'delta_CO2               ', &
        'y_air                   ', 'n_Y_SDV_air_296         ', &
        'Y_SDV_air_296           ', &
        'lm_flag                 ', 'lm_air_Y_200            ', &
        'lm_air_G_200            ', 'lm_air_Y_250            ', &
        'lm_air_G_250            ', 'lm_air_Y_296            ', &
        'lm_air_G_296            ', 'lm_air_Y_340            ', &
        'lm_air_G_340            ', 'lm_self_Y_200           ', &
        'lm_self_G_200           ', 'lm_self_Y_250           ', &
        'lm_self_G_250           ', 'lm_self_Y_296           ', &
        'lm_self_G_296           ', 'lm_self_Y_340           ', &
        'lm_self_G_340           ' ]

   logical, public :: hdf_have(HDF_NVAL) = .false.

   integer(hid_t)   :: fid = -1, did = -1, dapl = -1
   integer(hsize_t) :: nrows = 0
   integer(hsize_t) :: nextrow = 0          ! 0-based next row for HDFNXT
   integer(hsize_t) :: firstrow = 0         ! 0-based first row read
   integer(hsize_t) :: w0 = 0, wn = 0       ! window: rows w0 .. w0+wn-1
   logical          :: isopen = .false.

   character(kind=c_char), allocatable, target :: wpar(:,:)   ! (160,NB)
   integer(c_int),         allocatable, target :: wmol(:)     ! (NB)
   real(c_double),         allocatable, target :: wval(:,:)   ! (NB,HDF_NVAL)

   integer(8) :: nskip_mol = 0              ! rows with molec_id > 47 (or < 1)
   integer(8) :: nskip_id(HDF_MOLMAX+1:999) = 0
   integer(8) :: nread = 0                  ! rows handed to LNFL
   integer(8) :: nwindows = 0

   character(len=256) :: hfile = ' '

   public :: hdf_open, hdf_next, hdf_get, hdf_summary

contains

   !----------------------------------------------------------------------------
   subroutine hdf_open (fname, vmin, ipr, ierr)
      character(len=*), intent(in)  :: fname
      real(dp),         intent(in)  :: vmin
      integer,          intent(in)  :: ipr
      integer,          intent(out) :: ierr

      integer          :: err, i, nmemb
      integer(hid_t)   :: ftype, fspace
      integer(hsize_t) :: dims(1), maxdims(1)
      integer(size_t)  :: cache_bytes, cache_slots
      character(len=64), allocatable :: mnames(:)
      character(len=64) :: mname
      integer          :: namelen
      logical          :: have_par, have_mol, have_nu

      ierr = 0
      hfile = fname

      call h5open_f (err)
      if (err /= 0) then
         ierr = 1
         return
      end if

      call h5fopen_f (trim(fname), H5F_ACC_RDONLY_F, fid, err)
      if (err /= 0) then
         write (ipr,'(a,a)') ' HDF5: cannot open file ', trim(fname)
         ierr = 2
         return
      end if

      ! A chunk cache large enough for one window of rows, so each chunk is
      ! decompressed once per window even though members are read one by one.
      call h5pcreate_f (H5P_DATASET_ACCESS_F, dapl, err)
      cache_bytes = 256_size_t * 1024_size_t * 1024_size_t
      cache_slots = 100003_size_t
      call h5pset_chunk_cache_f (dapl, cache_slots, cache_bytes, 1.0, err)

      call h5dopen_f (fid, 'lbl', did, err, dapl)
      if (err /= 0) then
         write (ipr,'(a)') ' HDF5: dataset /lbl not found'
         ierr = 3
         return
      end if

      call h5dget_space_f (did, fspace, err)
      call h5sget_simple_extent_dims_f (fspace, dims, maxdims, err)
      call h5sclose_f (fspace, err)
      nrows = dims(1)

      ! member names
      call h5dget_type_f (did, ftype, err)
      call h5tget_nmembers_f (ftype, nmemb, err)
      allocate (mnames(nmemb))
      do i = 1, nmemb
         mname = ' '
         call h5tget_member_name_f (ftype, i-1, mname, namelen, err)
         mnames(i) = mname(1:min(namelen,64))
      end do
      call h5tclose_f (ftype, err)

      have_par = any(mnames == 'par_line')
      have_mol = any(mnames == 'molec_id')
      have_nu  = any(mnames == 'nu')
      do i = 1, HDF_NVAL
         hdf_have(i) = any(mnames == HDF_VALNAME(i))
      end do
      ! the coupling table is used only when all of its columns are present
      if (.not. all(hdf_have(IV_LMFLG:HDF_NVAL))) &
           hdf_have(IV_LMFLG:HDF_NVAL) = .false.

      if (.not.(have_par .and. have_mol .and. have_nu)) then
         write (ipr,'(a)') ' HDF5: required member(s) missing from /lbl:'
         if (.not.have_par) write (ipr,'(5x,a)') 'par_line'
         if (.not.have_mol) write (ipr,'(5x,a)') 'molec_id'
         if (.not.have_nu)  write (ipr,'(5x,a)') 'nu'
         ierr = 4
         return
      end if

      allocate (wpar(160,NB), wmol(NB), wval(NB,HDF_NVAL))

      firstrow = first_row_ge (vmin)
      nextrow  = firstrow
      wn       = 0
      isopen   = .true.

   end subroutine hdf_open

   !----------------------------------------------------------------------------
   ! First row whose nu >= vmin, by binary search on the sorted nu column,
   ! backed off a little so rounding of par_line nu can never lose a line
   ! (LNFL rejects lines below VMIN itself).
   integer(hsize_t) function first_row_ge (vmin) result (k)
      real(dp), intent(in) :: vmin
      integer(hsize_t) :: lo, hi, mid
      real(c_double)   :: v

      lo = 0
      hi = nrows
      do while (lo < hi)
         mid = lo + (hi - lo) / 2
         v = read_nu (mid)
         if (v < vmin) then
            lo = mid + 1
         else
            hi = mid
         end if
      end do
      k = max(lo, 64_hsize_t) - 64_hsize_t
   end function first_row_ge

   real(c_double) function read_nu (row)
      integer(hsize_t), intent(in) :: row
      real(c_double), target :: v(1)
      call read_member ('nu', H5T_NATIVE_DOUBLE, c_loc(v), row, 1_hsize_t)
      read_nu = v(1)
   end function read_nu

   !----------------------------------------------------------------------------
   ! Read one member of rows start .. start+count-1 into buf.
   subroutine read_member (name, basetype, buf, start, count)
      character(len=*), intent(in) :: name
      integer(hid_t),   intent(in) :: basetype
      type(c_ptr),      intent(in) :: buf
      integer(hsize_t), intent(in) :: start, count

      integer          :: err
      integer(hid_t)   :: ctype, fspace, mspace
      integer(size_t)  :: tsize
      integer(hsize_t) :: off(1), cnt(1)
      type(c_ptr)      :: pbuf

      pbuf = buf
      call h5tget_size_f (basetype, tsize, err)
      call h5tcreate_f (H5T_COMPOUND_F, tsize, ctype, err)
      call h5tinsert_f (ctype, name, 0_size_t, basetype, err)

      off(1) = start
      cnt(1) = count
      call h5dget_space_f (did, fspace, err)
      call h5sselect_hyperslab_f (fspace, H5S_SELECT_SET_F, off, cnt, err)
      call h5screate_simple_f (1, cnt, mspace, err)

      call h5dread_f (did, ctype, pbuf, err, mspace, fspace)
      if (err /= 0) then
         write (*,*) ' HDF5: read failed for member ', trim(name)
         stop ' LNFL HDF5 READ ERROR '
      end if

      call h5sclose_f (mspace, err)
      call h5sclose_f (fspace, err)
      call h5tclose_f (ctype, err)
   end subroutine read_member

   !----------------------------------------------------------------------------
   ! Load the window of rows starting at row0 (0-based).
   subroutine load_window (row0)
      integer(hsize_t), intent(in) :: row0
      integer          :: err, i
      integer(hid_t)   :: stype
      integer(hsize_t) :: n
      real(c_double)   :: qnan

      n = min(int(NB,hsize_t), nrows - row0)
      w0 = row0
      wn = n
      if (n <= 0) return
      nwindows = nwindows + 1

      call h5tcopy_f (H5T_FORTRAN_S1, stype, err)
      call h5tset_size_f (stype, 160_size_t, err)
      call h5tset_strpad_f (stype, H5T_STR_SPACEPAD_F, err)
      call read_member ('par_line', stype, c_loc(wpar), row0, n)
      call h5tclose_f (stype, err)

      call read_member ('molec_id', H5T_NATIVE_INTEGER, c_loc(wmol), row0, n)

      qnan = ieee_value (qnan, ieee_quiet_nan)
      do i = 1, HDF_NVAL
         if (hdf_have(i)) then
            call read_member (trim(HDF_VALNAME(i)), H5T_NATIVE_DOUBLE, &
                              c_loc(wval(1,i)), row0, n)
         else
            wval(1:n,i) = qnan
         end if
      end do
   end subroutine load_window

   subroutine ensure_row (row)
      integer(hsize_t), intent(in) :: row
      if (row < w0 .or. row >= w0 + wn) call load_window (row)
   end subroutine ensure_row

   !----------------------------------------------------------------------------
   subroutine hdf_next (rec, irow, iend)
      character(len=160), intent(out) :: rec
      integer,            intent(out) :: irow
      integer,            intent(out) :: iend

      integer :: i, k, m

      irow = 0
      iend = 0
      do
         if (nextrow >= nrows) then
            iend = 1
            rec = ' '
            return
         end if
         call ensure_row (nextrow)
         i = int(nextrow - w0) + 1
         m = wmol(i)
         if (m >= 1 .and. m <= HDF_MOLMAX) exit
         nskip_mol = nskip_mol + 1
         if (m > HDF_MOLMAX .and. m <= 999) nskip_id(m) = nskip_id(m) + 1
         nextrow = nextrow + 1
      end do

      do k = 1, 160
         rec(k:k) = wpar(k,i)
      end do
      nextrow = nextrow + 1
      irow = int(nextrow)            ! 1-based row of the record just returned
      nread = nread + 1
   end subroutine hdf_next

   !----------------------------------------------------------------------------
   subroutine hdf_get (irow, vals)
      integer,  intent(in)  :: irow
      real(dp), intent(out) :: vals(HDF_NVAL)
      integer(hsize_t) :: row
      integer :: i

      row = int(irow,hsize_t) - 1
      call ensure_row (row)
      i = int(row - w0) + 1
      vals(:) = wval(i,:)
   end subroutine hdf_get

   !----------------------------------------------------------------------------
   subroutine hdf_summary (ipr)
      integer, intent(in) :: ipr
      integer :: i, m

      write (ipr,'(/,a)') ' HDF5 LINE FILE (HITRANonline export)'
      write (ipr,'(5x,a,a)')  'file               : ', trim(hfile)
      write (ipr,'(5x,a,i12)') 'rows in /lbl       : ', nrows
      write (ipr,'(5x,a,i12)') 'first row searched : ', firstrow + 1
      write (ipr,'(5x,a,i12)') 'rows passed to LNFL: ', nread
      write (ipr,'(5x,a,i12)') 'rows skipped, ID>47: ', nskip_mol
      do m = HDF_MOLMAX+1, 999
         if (nskip_id(m) > 0) write (ipr,'(9x,a,i4,a,i10)') &
              'molec_id', m, ' :', nskip_id(m)
      end do
      write (ipr,'(5x,a)') 'optional members used for broadening/coupling:'
      do i = 1, IV_LMFLG - 1
         if (hdf_have(i)) then
            write (ipr,'(9x,a24,a)') HDF_VALNAME(i), ' present'
         else
            write (ipr,'(9x,a24,a)') HDF_VALNAME(i), ' NOT IN FILE'
         end if
      end do
      if (all(hdf_have(IV_LMFLG:HDF_NVAL))) then
         write (ipr,'(9x,a)') 'lm_flag, lm_air_*, lm_self_* present ' // &
              '(AER line-coupling tables; used where lm_flag > 0)'
      else if (any(hdf_have(IV_LMFLG:HDF_NVAL))) then
         write (ipr,'(9x,a)') 'lm_* columns INCOMPLETE: not used'
      end if
   end subroutine hdf_summary

end module lnfl_hdf_mod

!-------------------------------------------------------------------------------
! External entry points for the fixed-form LNFL code
!-------------------------------------------------------------------------------
subroutine HDFOPN (FNAME, VMIN, IPR, IERR)
   use lnfl_hdf_mod, only: hdf_open
   implicit none
   character(len=*), intent(in)  :: FNAME
   double precision, intent(in)  :: VMIN
   integer,          intent(in)  :: IPR
   integer,          intent(out) :: IERR
   call hdf_open (FNAME, VMIN, IPR, IERR)
end subroutine HDFOPN

subroutine HDFNXT (REC, IROW, IEND)
   use lnfl_hdf_mod, only: hdf_next
   implicit none
   character(len=160), intent(out) :: REC
   integer,            intent(out) :: IROW, IEND
   call hdf_next (REC, IROW, IEND)
end subroutine HDFNXT

subroutine HDFGET (IROW, VALS)
   use lnfl_hdf_mod, only: hdf_get, HDF_NVAL
   implicit none
   integer,          intent(in)  :: IROW
   double precision, intent(out) :: VALS(HDF_NVAL)
   call hdf_get (IROW, VALS)
end subroutine HDFGET

subroutine HDFSUM (IPR)
   use lnfl_hdf_mod, only: hdf_summary
   implicit none
   integer, intent(in) :: IPR
   call hdf_summary (IPR)
end subroutine HDFSUM

! Returns 1 when this executable was built with HDF5 support.
integer function HDFAVL ()
   implicit none
   HDFAVL = 1
end function HDFAVL
