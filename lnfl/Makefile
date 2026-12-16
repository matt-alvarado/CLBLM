# Build LNFL for CLBLM.
#
#   make                 # gfortran, no HDF5 support (the HDF5 keyword stops)
#   make HDF5=1          # with the HDF5 reader, using the h5fc wrapper
#   make FC=ifort FFLAGS_LEGACY= UTIL=util_linux_intel.f90
#
# LNFL is a single-precision, fixed-form Fortran 77 code. Recent gfortran
# (>= 10) rejects its argument-type mismatches unless -fallow-argument-mismatch
# is given. The HDF5 reader (src/lnfl_hdf.f90) needs the Fortran HDF5 library
# (e.g. Debian/Ubuntu libhdf5-dev, which provides h5fc).

FC            = gfortran
FFLAGS        ?= -O2 -frecord-marker=4
FFLAGS_LEGACY ?= -fallow-argument-mismatch -std=legacy -w
UTIL          ?= util_gfortran.f90
HDF5          ?= 0
HDF5_FC       ?= h5fc

BUILD = build
EXE   = lnfl

ifeq ($(HDF5),1)
  LINK   = $(HDF5_FC)
  HDFSRC = src/lnfl_hdf.f90
  HDFCMP = $(HDF5_FC)
else
  LINK   = $(FC)
  HDFSRC = src/lnfl_hdf_stub.f90
  HDFCMP = $(FC)
endif

OBJS = $(BUILD)/lnfl.o $(BUILD)/util.o $(BUILD)/lnfl_hdf.o

.PHONY: all clean FORCE

all: $(EXE)

$(EXE): $(OBJS)
	$(LINK) $(FFLAGS) -o $@ $(OBJS)

$(BUILD)/lnfl.o: src/lnfl.f | $(BUILD)
	$(FC) $(FFLAGS) $(FFLAGS_LEGACY) -c -o $@ $<

$(BUILD)/util.o: src/$(UTIL) | $(BUILD)
	$(FC) $(FFLAGS) $(FFLAGS_LEGACY) -J$(BUILD) -c -o $@ $<

# Rebuilt every time so that switching HDF5=0/1 cannot leave a stale object.
$(BUILD)/lnfl_hdf.o: $(HDFSRC) FORCE | $(BUILD)
	$(HDFCMP) $(FFLAGS) -J$(BUILD) -c -o $@ $(HDFSRC)

$(BUILD):
	mkdir -p $(BUILD)

clean:
	rm -rf $(BUILD) $(EXE)
