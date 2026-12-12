# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import inspect
import os

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack.package import *

class Genie(AutotoolsPackage):
    """GENIE is an international collaboration of scientists that plays the
    leading role in the development of comprehensive physics models for
    the simulation of neutrino interactions, and performs a highly-developed
    global analysis of neutrino scattering data."""

    homepage = "https://www.genie-mc.org"
    url = "https://github.com/GENIE-MC/Generator/archive/R-3_00_06.tar.gz"

    def url_for_version(self, version):
        return "https://github.com/GENIE-MC/Generator/archive/R-{0}.tar.gz".format(
            version.underscored
        )

    version("3.08.00", sha256="9f3a4e5692f564b56396e401001848042b6552a270c9454cf42441244628d01e")
    version("3.06.02", sha256="5770346d888bbac7a80872e7aa01953437ab867e335e39cc7412c9b83a0b4e2a")
    version("3.06.00", sha256="4c82c555b8dfcaba1cc8fd41e06e194897c30607aa17e277eb7c862fb88b825d")
    version("3.04.02", sha256="c5935aea86d2ba9897ab55bb581622c561575957d19e572691d3bc0833ed9512")
    version("3.04.00", sha256="72cf8a119cc59d03763b11afad1a82c0974a06677bf1c154b7c2a90d9f1529c1")
    version("3.02.02", sha256="46b160de7c3d9d14242489c4d8d875193288d25a52e7f8bfb9d14bbcb6076eb5")
    version("3.02.00", sha256="09a85113e3a63a09bfcbaf03af2d73c1f645d31a3b3bc404c5cc509193dcad17")
    version("3.00.06", sha256="ab56ea85d0c1d09029254365bfe75a1427effa717389753b9e0c1b6c2eaa5eaf")
    version("3.00.04", sha256="53f034618fef9f7f0e17d1c4ed72743e4bba590e824b795177a1a8a8486c861e")
    version("3.00.02", sha256="34d6c37017b2387c781aea7bc727a0aac0ef45d6b3f3982cc6f3fc82493f65c3")
    version("3.0.0b4", sha256="41100dd5141a7e2c934faaaf22f244deda08ab7f03745976dfed0f31e751e24e")
    version("3.00.00", sha256="3953c7d9f1f832dd32dfbc0b9260be59431206c204aec6ab0aa68c01176f2ae6")
    version("3.06.02.sbn4",
            url="https://github.com/SBNSoftware/Generator/archive/refs/tags/v3_06_02_sbn4.tar.gz",
            sha256="eb1c261d2d9e74499a16616891f30e8484eb2f1eb689a1d9925b0ccaa35c4543")

    parallel = False

    resource(
        name="reweight",
        url="https://github.com/GENIE-MC/Reweight/archive/R-1_00_02.tar.gz",
        sha256="58d5ad9c7f2bb3015be506bf40fe7b9e12e8f4ae7f2223cbebb568adb7e8fb19",
        placement="Reweight",
        when="@3.00.02:3.00.05",
    )
    resource(
        name="reweight",
        url="https://github.com/GENIE-MC/Reweight/archive/R-1_00_06.tar.gz",
        sha256="58d5ad9c7f2bb3015be506bf40fe7b9e12e8f4ae7f2223cbebb568adb7e8fb19",
        placement="Reweight",
        when="@3.00.06:3.03.99",
    )
    resource(
        name="reweight",
        url="https://github.com/GENIE-MC/Reweight/archive/R-1_02_02.tar.gz",
        sha256="741b323381079d0764b14095b12a16049930cbdfac182110fdda3c3263fb37b3",
        placement="Reweight",
        when="@3.04",
    )

    resource(
        name="reweight",
        url="https://github.com/GENIE-MC/Reweight/archive/R-1_04_02.tar.gz",
        sha256="d0d0ebcbb47936bd1b5f3efa07782589208e830ed019922a3daee267d781fa6a",
        placement="Reweight",
        when="@3.06:",
    )

    resource(
        name="reweight",
        url="https://github.com/SBNSoftware/Reweight/archive/refs/tags/v3_06_02_sbn4.tar.gz",
        sha256="76a8a59f32628d61085142a960d473717ecc70a545d296f8a8d71a0a12c9248c5",
        placement="Reweight",
        when="@3.06.02.sbn4",
    )


    variant(
        "cxxstd",
        default="17",
        values=("default", "98", "11", "14", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    variant("lhapdf", default=True, description="build with lhapdf")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    # Use mainline spack gettext for lhapdf
    depends_on("lhapdf" , when="+lhapdf")

    # Issues caused by default root cxxstd being 11
    depends_on("root @6.24.08:6.30.06 +pythia6 cxxstd=14", when="cxxstd=14")
    depends_on("root @6.24.08:6.30.06 +pythia6 cxxstd=17", when="cxxstd=17")
    depends_on("root @6.24.08:6.30.06 +pythia6 cxxstd=17", when="cxxstd=default")
    depends_on("root @6.24.08:6.30.06 +pythia6 cxxstd=20", when="cxxstd=20")

    depends_on("root")
    depends_on("root-egpythia6", when="@:3.06^root@6.32:")
    depends_on("pythia6+root", when="@:3.06^root@:6.30")
    depends_on("pythia8+root", when="@3.08:")
    depends_on("pythia8", when="@3.06.02.sbn4")
    depends_on("libxml2")
    depends_on("log4cpp")
    depends_on("gsl")

    patch("patch/genie-r21210.patch", when="@2_12_10")
    patch("patch/genie-r30006.patch", when="@3.00.06")

    patch("patch/sles-cnl.patch", when="platform=cray")
    patch("patch/root_subdir.patch", when="@:3.04")

    patch("patch/GENIE-Generator.patch", when="@3.04.00")
    patch("patch/GENIE-Reweight.patch", when="@3.04.02", level=0)

    # @when("os=almalinux9") patch should be applied on polaris too
    def patch(self):
        filter_file(r'-lnsl','','src/make/Make.include')

    def configure_args(self):
        args = [
            "--enable-rwght",
            "--enable-fnal",
            "--enable-atmo",
            "--enable-event-server",
            "--enable-nucleon-decay",
            "--enable-nnbar-oscillation",
            "--with-pythia6-lib={0}".format(self.spec["pythia6"].prefix.lib),
            "--with-libxml2-inc={0}/libxml2".format(self.spec["libxml2"].prefix.include),
            "--with-libxml2-lib={0}".format(self.spec["libxml2"].prefix.lib),
            "--with-log4cpp-inc={0}".format(self.spec["log4cpp"].prefix.include),
            "--with-log4cpp-lib={0}".format(self.spec["log4cpp"].prefix.lib),
            "--with-optimiz-level=O3",
        ]
        if self.spec.satisfies("^pythia8"):
            args.extend(
                [
                    "--with-pythia8-lib={0}".format(self.spec["pythia8"].prefix.lib),
                    "--with-pythia8-inc={0}".format(self.spec["pythia8"].prefix.include),
                ]
            )
        if self.spec.satisfies("^lhapdf@6:"):
            args.extend(
                [
                    "--enable-lhapdf6",
                    "--with-lhapdf6-lib={0}".format(self.spec["lhapdf"].prefix.lib),
                    "--with-lhapdf6-inc={0}".format(self.spec["lhapdf"].prefix.include),
                ]
            )
        elif self.spec.satisfies("^lhapdf@5:"):
            args.extend(
                [
                    "--enable-lhapdf5",
                    "--with-lhapdf5-lib={0}".format(self.spec["lhapdf"].prefix.lib),
                    "--with-lhapdf5-inc={0}".format(self.spec["lhapdf"].prefix.include),
                ]
            )
        elif self.spec.satisfies("^lhapdf"):
            args.extend(
                [
                    "--enable-lhapdf",
                    "--with-lhapdf-lib={0}".format(self.spec["lhapdf"].prefix.lib),
                    "--with-lhapdf-inc={0}".format(self.spec["lhapdf"].prefix.include),
                ]
            )
        return args

    @run_before("configure")
    def add_to_configure_env(self):
        inspect.getmodule(self).configure.add_default_env("GENIE", self.stage.source_path)
        inspect.getmodule(self).configure.add_default_env(
            "GENIE_REWEIGHT", "{0}/Reweight".format(self.stage.source_path)
        )
        inspect.getmodule(self).configure.add_default_env(
            "LD_LIBRARY_PATH", "{0}/lib".format(self.stage.source_path)
        )

    @run_before("build")
    def add_to_make_env(self):
        inspect.getmodule(self).make.add_default_env("GENIE", self.stage.source_path)
        inspect.getmodule(self).make.add_default_env(
            "GENIE_REWEIGHT", "{0}/Reweight".format(self.stage.source_path)
        )
        inspect.getmodule(self).make.add_default_env(
            "LD_LIBRARY_PATH", "{0}/lib".format(self.stage.source_path)
        )

    def build(self, spec, prefix):
        with working_dir(self.build_directory):
            make()
        with working_dir("{0}/Reweight".format(self.stage.source_path)):
            make()

    def install(self, spec, prefix):
        mkdirp(prefix.bin)
        mkdirp(prefix.lib)
        mkdirp(prefix.lib64)
        mkdirp(prefix.include)
        mkdirp(prefix.src)
        mkdirp(prefix.config) # necessary for tune functionality
        mkdirp(prefix.data) # necessary for PDG library lookup

        with working_dir(self.build_directory):
            make("install")
        with working_dir("{0}/Reweight".format(self.stage.source_path)):
            make("install")

    @run_after("install")
    def install_required_src(self):
        # Install things from the source tree that are required.
        install_tree(
            os.path.join(self.stage.source_path, "src", "scripts"),
            os.path.join(self.prefix, "src", "scripts"),
        )
        src_make_dir = os.path.join(self.prefix, "src", "make", "")
        config_dir = os.path.join(self.prefix, "config", "")
        data_dir = os.path.join(self.prefix, "data", "")
        # mkdirp(src_make_dir)
        install_tree(os.path.join(self.stage.source_path, "src", "make"), src_make_dir)
        install_tree(os.path.join(self.stage.source_path, "config"), config_dir)
        install_tree(os.path.join(self.stage.source_path, "data"), data_dir)

    def setup_build_environment(self, spack_env):
        spack_env.set("GENIE", self.stage.source_path)
        spack_env.set("ROOT_INCLUDE_PATH", os.path.join(self.stage.source_path, "src"))
        spack_env.set("GENIE_VERSION", "v{0}".format(self.version.underscored))
        # Ensure Root can find headers for autoparsing.
        for d in self.spec.traverse(
            root=False,
            cover="nodes",
            order="post",
            deptype=("link"),
            direction="children",
        ):
            spack_env.prepend_path("ROOT_INCLUDE_PATH", str(self.spec[d.name].prefix.include))

    def flag_handler(self, name, flags):
        if name == "cxxflags":
            cxxstd = self.spec.variants["cxxstd"].value
            if cxxstd != "default":
                flags.append(getattr(self.compiler, f"cxx{cxxstd}_flag"))
            if cxxstd == "20":
                flags.append("-Wno-error")
        return (flags, None, None)

    def setup_run_environment(self, run_env):
        run_env.prepend_path("PATH", self.prefix.bin)
        run_env.set("GENIE", self.prefix)
        run_env.set("GENIE_VERSION", "v{0}".format(self.version.underscored))
        # Ensure Root can find headers for autoparsing.
        for d in self.spec.traverse(
            root=False,
            cover="nodes",
            order="post",
            deptype=("link"),
            direction="children",
        ):
            run_env.prepend_path("ROOT_INCLUDE_PATH", str(self.spec[d.name].prefix.include))
        run_env.prepend_path("ROOT_INCLUDE_PATH", self.prefix.include)
        run_env.append_path("ROOT_INCLUDE_PATH", "{0}/GENIE".format(self.prefix.include))

    def setup_dependent_build_environment(self, spack_env, dspec):
        spack_env.set("GENIE", self.prefix)
        spack_env.set("GENIE_VERSION", "v{0}".format(self.version.underscored))
        spack_env.prepend_path("PATH", self.prefix.bin)
        spack_env.prepend_path("ROOT_INCLUDE_PATH", self.prefix.include)
        spack_env.append_path("ROOT_INCLUDE_PATH", "{0}/GENIE".format(self.prefix.include))
        spack_env.append_path("LD_LIBRARY_PATH", self.prefix.lib)

    @run_after("install")
    def version_file(self):
        f = open(join_path(self.spec.prefix, "VERSION"), "w")
        f.write(str(self.version))
        f.close()
