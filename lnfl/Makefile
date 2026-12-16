# Build LNFL for CLBLM.
#
#   make                 # gfortran, no HDF5 support
#   make FC=ifort FFLAGS_LEGACY= UTIL=util_linux_intel.f90
#
# LNFL is a single-precision, fixed-form Fortran 77 code. Recent gfortran
# (>= 10) rejects its argument-type mismatches unless -fallow-argument-mismatch
# is given.

FC            = gfortran
FFLAGS        ?= -O2 -frecord-marker=4
FFLAGS_LEGACY ?= -fallow-argument-mismatch -std=legacy -w
UTIL          ?= util_gfortran.f90

SRC  = src/lnfl.f src/$(UTIL)
EXE  = lnfl

.PHONY: all clean

all: $(EXE)

$(EXE): $(SRC)
	$(FC) $(FFLAGS) $(FFLAGS_LEGACY) -o $@ $(SRC)

clean:
	rm -f $(EXE) *.o *.mod
