# Overlay of the builtin delphes package.
#
# Since delphes/delphes@2a363b3d (master, 2026-11-30) Delphes builds a web
# event display (display7) whenever ROOT provides EVE7, which is the case for
# the stack's root +root7 +webgui. Its dictionary includes ROOT's REve headers,
# and ROOT/REveElement.hxx includes nlohmann/json.hpp. Spack's ROOT uses an
# external nlohmann-json (builtin_nlohmannjson=OFF), whose include directory is
# not in ROOT_INCLUDE_DIRS, so rootcling fails with
# "'nlohmann/json.hpp' file not found". display7 cannot be switched off from
# the command line (DELPHES_EVE7 is computed, not an option).
#
# Depend on nlohmann-json (the same one ROOT links to) and add its include
# directory to display7's include path, which ROOT_GENERATE_DICTIONARY passes
# on to rootcling. Drop this overlay once Delphes finds nlohmann-json itself.

import os

from spack_repo.builtin.packages.delphes.package import Delphes as BuiltinDelphes

from spack.package import *


class Delphes(BuiltinDelphes):
    __doc__ = BuiltinDelphes.__doc__

    depends_on("nlohmann-json", when="@master")

    def patch(self):
        display7 = join_path("display7", "CMakeLists.txt")
        if self.spec.satisfies("@master") and os.path.exists(display7):
            filter_file(
                r"\$\{DelphesExternals_INCLUDE_DIR\}",
                "${DelphesExternals_INCLUDE_DIR}\n  ${NLOHMANN_JSON_INCLUDE_DIR}",
                display7,
            )

    def cmake_args(self):
        args = super().cmake_args()
        if self.spec.satisfies("@master"):
            json_include = self.spec["nlohmann-json"].prefix.include
            args.append(self.define("NLOHMANN_JSON_INCLUDE_DIR", json_include))
        return args
