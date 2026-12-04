# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import spack.util.spack_json as sjson
import spack.util.web
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *


def sanitize_environments(*args):
    for env in args:
        for var in (
            "PATH",
            "CET_PLUGIN_PATH",
            "LDSHARED",
            "LD_LIBRARY_PATH",
            "DYLD_LIBRARY_PATH",
            "LIBRARY_PATH",
            "CMAKE_PREFIX_PATH",
            "ROOT_INCLUDE_PATH",
        ):
            env.prune_duplicate_paths(var)
            env.deprioritize_system_paths(var)


class IfdhArt(CMakePackage):
    """The ifdh_art package provides ART service access to the libraries
    from the ifdhc package."""

    homepage = "https://cdcvs.fnal.gov/redmine/projects/ifdh-art/wiki"
    git = "https://github.com/art-framework-suite/ifdh-art.git"
    url = "https://github.com/art-framework-suite/ifdh-art/archive/refs/tags/v2_12_05.tar.gz"
    list_url = "https://api.github.com/repos/art-framework-suite/ifdh-art/tags"

    version("2.18.03", sha256="37fa116f2a6d19354bcd8b309af894bc8a1827f3df4b7650f1c3493210f98f8e")
    version("2.18.02", sha256="51a45b65a0feefcac0011a77e6cf2a73e0d187cc745df16d700e56ef8e3593da")
    version("2.18.01", sha256="68b9d67afdcd82df5b9607794639e0a6f2f2df5ab7da340453ba760937e46308")
    version("2.18.00", sha256="890665a7de3bab4b2d34efe21038dca66d3c99e24f064c476c9b5b028eff959b")
    version("2.17.09", sha256="af4e97392bc9d44d6123cc1d45377286b168da0c3a382eb29e2714ea9338d7bd")
    version("2.17.08", sha256="91fb581ef2a8b70679d1f96a13d0ab5fd5eaa92722bbe78147a2f89cbe6209a8")
    version("2.17.07", sha256="ca59d5357e4e7948fcb5010d8f2505da973c5ebd76b3de9888bda49814338137")
    version("2.17.06", sha256="fed29b9ca80e8e956b8d60e915f94972ee50ed42fce346dd6f2151420d22b455")
    version("2.17.05", sha256="859309ad912bbe7dbe70ef5f4375f085a7dd449f0b964fcd240cd4f9eafed954")
    version("2.17.04", sha256="f65650ce3728620968eee6c7612469c1a669e34e84e4251dda0c9d7c9a00ac31")
    version("2.17.03", sha256="79a43571633eedb88a408002a551b1f6a649605c0079663ac826169b768f1ff4")
    version("2.17.02", sha256="82c8bdc9c6afda62e2af7670e93cc41b305cf7f11701d1fe9dac032e5740a73c")
    version("2.17.01", sha256="40874945c3af876bef9b668e296726ab834bc9bcd6cd11c6ff73fcfc29dd870b")
    version("2.17.00", sha256="d6f10c2516450550f48441f58867456a3dbdccd1c80d6a61bff7095becba3751")
    version("2.16.03", sha256="5eee1dacf513363464bcdbda0de91f21c36ac3b9d9232d6cfc77d27d8d4871de")
    version("2.16.02", sha256="a39d83228f4c41463ef95bb44abf4f8c857c1c27d91d4e0376f623a99a82ba11")
    version("2.16.01", sha256="5f0370354bdfaadfa33197b38756766f9a985255cc2728f532d04f3cd1748f58")
    version("2.16.00", sha256="5fb6dd94c81cea33374bf3346e58cba2a43f6c22c2bd5628ac35f59474ce5c26")
    version("2.15.08", sha256="2adca526dd74ba614ae5562d1b7498210be39bb0ebac9ef7d1ee4b208b9603c6")
    version("2.15.07", sha256="3e3ed9421304402a75671680b453b1a101fb2e111808c4697c6375d2a3e4ffcb")
    version("2.15.06", sha256="a3bf2771c1a3a1cd537128eb1a3a7a4848ea0b97471db8b6d250db192d668a7d")
    version("2.15.05", sha256="88407dfc693bf7abbad2a58618b4c9fe03f657878c2dca5b622b620a7f33f227")
    version("2.15.04", sha256="3cbd73f83f0b063079a71bedda5d026de90a0fa54200b583186728a129cf8a8f")
    version("2.15.03", sha256="b89375722f012553b1f1381fe6ad7ec04e3bc81ccdc744f69650abd176b4c618")
    version("2.15.02", sha256="63d9d3ad6175f6cc720fdcca62a8a7a81d157f4b7e9a23878843c3fe6d1799a3")
    version("2.15.01", sha256="a814ad0e143b8f520cfdcb26f9dac6bfee28d6a65f0b5e0ef089328d96c4f50a")
    version("2.15.00", sha256="900500e7d713c7b87b02c649142d3dacf67ef265b5bb7f425a258691fe9696d1")
    version("2.14.07", sha256="da073fa8ce4c087fc0c46ab921307792a9a6165c0104a705ffe8e5349e38aceb")
    version("2.14.06", sha256="7dc4773474f99f8abadae11d793006850d4d7db46d2ce7d6681b52c21c7776a9")
    version("2.14.05", sha256="7c409a52c5ef28d27b395430f3ad1cfedd9ff39222c952be1539af271d63a6cd")
    version("2.13.14", sha256="e71b3413ac8bad210d6e960ee3c17de92bd34958510c020f1c2005efc5269989")
    version("2.13.13", sha256="215d738a0cb4a40c51346c4eaf36358667a1ca52aa703bc89e427fc493603d82")
    version("2.13.00", sha256="d9b59c4181051d6b86ee346c562faaac7d4c5c0eeef37f159e2b1757859d4516")
    version("2.12.05", sha256="f783e6e06d6d26f58b44c68d76d6b404bfe80a57918f4d7490090495f3ef35d1")
    version("2.12.04", sha256="10999a6cbf1f55f51dcba91c9631a2dc06d04ffc6230bfe3b3421f84ccb207b1")
    version("develop", branch="develop", get_full_repo=True)
    version("MVP1a", branch="feature/Spack-MVP1a")

    def url_for_version(self, version):
        url = "https://github.com/art-framework-suite/{0}/archive/v{1}.tar.gz"
        return url.format(self.name, version.underscored)

    def fetch_remote_versions(self, concurrency=None):
        return dict(
            map(
                lambda v: (v.dotted, self.url_for_version(v)),
                [
                    Version(d["name"][1:])
                    for d in sjson.load(
                        spack.util.web.read_from_url(
                            self.list_url, accept_content_type="application/json"
                        )[2]
                    )
                    if d["name"].startswith("v")
                ],
            )
        )

    patch("cetmodules2.patch", when="@develop")
    patch("v2_12_05.patch", when="@2.12.05")

    variant(
        "cxxstd",
        default="17",
        values=("14", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("art")
    depends_on("ifdhc")
    depends_on("ifbeam")
    depends_on("nucondb")
    depends_on("libwda")
    depends_on("cetmodules", type="build")

    def cmake_args(self):
        args = ["-DCMAKE_CXX_STANDARD={0}".format(self.spec.variants["cxxstd"].value)]
        return args

    def setup_dependent_build_environment(self, spack_env, dspec):
        # Ensure we can find plugin libraries.
        spack_env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        spack_env.prepend_path("PATH", self.prefix.bin)

    def setup_run_environment(self, run_env):
        # Ensure we can find plugin libraries.
        run_env.prepend_path("CET_PLUGIN_PATH", self.prefix.lib)
        run_env.prepend_path("PATH", self.prefix.bin)

    @run_after("install")
    def rename_README(self):
        import os

        if os.path.exists(join_path(self.spec.prefix, "README")):
            os.rename(
                join_path(self.spec.prefix, "README"),
                join_path(self.spec.prefix, "README_%s" % self.spec.name),
            )
