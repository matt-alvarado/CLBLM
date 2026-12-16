!-------------------------------------------------------------------------------
! lnfl_hdf_stub.f90
!
! Stand-ins for the HDF5 reader (lnfl_hdf.f90) when LNFL is built without the
! HDF5 library. HDFAVL returns 0 so LNFL can report that the HDF5 keyword is
! unavailable; the other routines are never reached.
!-------------------------------------------------------------------------------
integer function HDFAVL ()
   implicit none
   HDFAVL = 0
end function HDFAVL

subroutine HDFOPN (FNAME, VMIN, IPR, IERR)
   implicit none
   character(len=*), intent(in)  :: FNAME
   double precision, intent(in)  :: VMIN
   integer,          intent(in)  :: IPR
   integer,          intent(out) :: IERR
   IERR = 99
end subroutine HDFOPN

subroutine HDFNXT (REC, IROW, IEND)
   implicit none
   character(len=160), intent(out) :: REC
   integer,            intent(out) :: IROW, IEND
   REC = ' '
   IROW = 0
   IEND = 1
end subroutine HDFNXT

subroutine HDFGET (IROW, VALS)
   implicit none
   integer,          intent(in)  :: IROW
   double precision, intent(out) :: VALS(11)
   VALS = 0.d0
   stop ' LNFL built without HDF5 '
end subroutine HDFGET

subroutine HDFSUM (IPR)
   implicit none
   integer, intent(in) :: IPR
end subroutine HDFSUM
