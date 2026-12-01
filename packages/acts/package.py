# Overlay of the builtin acts package.
#
# Since acts-project/acts#6302 (acts@main, 2026-11-26) the GNN plugin manages
# its module-map device memory with vecmem, so +gnn turns on ACTS_SETUP_VECMEM.
# The builtin recipe passes ACTS_USE_SYSTEM_LIBS=ON, which makes CMake look for
# an installed vecmem, but it only depends on vecmem for +traccc. With +gnn and
# ~traccc the configure step then fails with "Could not find a package
# configuration file provided by vecmem".
#
# Add the missing dependency for @main +gnn (the version floor is the one the
# acts CMakeLists asks for). Drop this overlay once the builtin recipe has it.

from spack_repo.builtin.packages.acts.package import Acts as BuiltinActs

from spack.package import *


class Acts(BuiltinActs):
    __doc__ = BuiltinActs.__doc__

    depends_on("vecmem@1.28.0:", when="@main +gnn")
