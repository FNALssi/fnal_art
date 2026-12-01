# Copyright 2013-2023 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


import os

from spack_repo.builtin.build_systems.cmake import CMakePackage, generator
from spack.package import *


class Triton(CMakePackage):
    """Triton Client Libraries and Examples"""

    homepage = "https://github.com/triton-inference-server/client"
    url = "https://github.com/triton-inference-server/client/archive/refs/heads/r23.09.zip"

    maintainers = ["marcmengel"]

    version("25.09", sha256="303740b02b5b73b07a0641845891a2f24d16856fc7335650c5777a6a7713f5b0")
    version("23.09", sha256="33ece9b6a0ee3c6b198afde5e955ec53bb5c2c30eafbb80f9bd940619f14307b")

    variant("cuda", default=False,
            description="Built with cuda options enabled"
            )

    generator("make")

    variant("thirdparty",
            default=True,
            description="Built with third party static libraries"
            )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("patchelf", type=("build"))

    depends_on("curl", type=("build","run"))
    depends_on("abseil-cpp", type=("build","run"), when="~thirdparty")
    depends_on("protobuf", type=("build", "run"), when="~thirdparty")
    depends_on("cuda", type=("build", "run"), when="+cuda")
    depends_on("googletest", type=("build", "run"), when="~thirdparty")
    depends_on("rapidjson", type=("build", "run"))
    depends_on("grpc", type=("build", "run"), when="~thirdparty")
    depends_on("re2", type=("build", "run"))
    depends_on("c-ares", type=("build", "run"))
    depends_on("openssl", type=("build", "run"))

    depends_on("py-setuptools", type="build")
    depends_on("py-wheel", type="build")
    depends_on("py-grpcio@1.62", type=("build", "run"))
    depends_on("py-grpcio-tools@1.62", type=("build", "run"))
    depends_on("py-numpy", type=("build","run"))
    depends_on("py-geventhttpclient", type=("build","run"))
    depends_on("py-python-rapidjson", type=("build","run"))

    def patch(self):
        if "~thirdparty" in self.spec:
            # clean out all the third-party stuff...
            filter_file( r'^ *-D[^C].*:PATH.*', '', 'CMakeLists.txt')
            filter_file( r'^ *-DC[^M].*:PATH.*', '', 'CMakeLists.txt')
            filter_file( r'FetchContent_MakeAvailable\(repo-third-party\)', '', 'CMakeLists.txt')

            filter_file( r'DEPENDS \${_.._client_depends}', '', 'CMakeLists.txt')
            filter_file( r'FetchContent_MakeAvailable\(googletest\)', 'find_package(googletest)', 'src/c++/CMakeLists.txt')

    @run_after("install")
    def rpath_fixup(self):
        if "~thirdparty" in self.spec:
            # for some reason one of the libraries isn't being rpathed right
            rp = [ self.spec["abseil-cpp"].prefix.lib64, self.spec["re2"].prefix.lib64]
            print("rpath is ", rp)
            patchelf = which("patchelf")
            with working_dir(self.prefix.lib64):
                patchelf("--add-rpath", ":".join(rp), "libgrpcclient.so")
        
    def build(self, pkg, spec):
        # this package writes a cmake_isntall.cmake that tries to put
        # external third-party bits (which we aren't building) in the
        # destination, so run an initial make that will fail, and then
        # clean them out
        make = which("make")
        if self.spec.variants['generator'].value == 'ninja':
            make = which("ninja")

        with working_dir(self.build_directory):
            if "~thirdparty" in spec:
                try:
                    make("cc-clients")
                except:
                    pass
                filter_file(
                    r'".*library/\.\./\.\./third-party.*"',
                    '',
                    'f{self.build_directory}/cc-clients/library/cmake_install.cmake'
                )
            make("all")

    def install(self, pkg, spec):
        # the 'make all' installs, no 'make install'
        return True

    def url_for_version(self, version):
        urlf = "https://github.com/triton-inference-server/client/archive/refs/heads/r{0}.zip"
        return urlf.format(version)

    # root_cmakelists_dir = "src/c++"

    def cmake_args(self):
        args = [
            "-DBUILD_SHARED_LIBS=ON",
            "-DTRITON_COMMON_REPO_TAG=r{0}".format(self.spec.version),
            "-DTRITON_THIRD_PARTY_REPO_TAG=r{0}".format(self.spec.version),
            "-DTRITON_CORE_REPO_TAG=r{0}".format(self.spec.version),
            "-DTRITON_ENABLE_CC_HTTP:BOOL=ON",
            "-DTRITON_ENABLE_CC_GRPC:BOOL=ON",
            "-DTRITON_ENABLE_JAVA_HTTP=OFF",
            "-DTRITON_ENABLE_PYTHON_HTTP:BOOL=ON",
            "-DTRITON_ENABLE_PYTHON_GRPC:BOOL==ON",
            "-DThreads_FOUND=ON",
            "-DCMAKE_THREAD_LIBS_INIT=-lpthread",
            "-DCMAKE_USE_PTHREADS_INIT:BOOL=ON",
            "-DCMAKE_INSTALL_LOCAL_ONLY:BOOL=ON",
        ]

        if "~thirdparty" in self.spec:
            args.append("-DTRITON_USE_THIRD_PARTY:BOOL=OFF")
        else:
            args.append("-DTRITON_USE_THIRD_PARTY:BOOL=ON")

        if "+cuda" in self.spec:
            args.append("-DTRITON_ENABLE_GPU:BOOL=ON")
            args.append("-DTRITON_ENABLE_METRICS_GPU:BOOL=ON")
        else:
            args.append("-DTRITON_ENABLE_GPU:BOOL=OFF")
            args.append("-DTRITON_ENABLE_METRICS_GPU:BOOL=OFF")

        return args

    def flag_handler(self, name, flags):
        if name == "cxxflags":
            flags.append("-I{0}".format(self.spec['rapidjson'].prefix.include))
        elif name == "ldflags":
            flags.append("-L{0}".format(self.spec['rapidjson'].prefix.lib64))
            flags.append("-L/lib64")
        return (flags, None, None)

    def setup_run_environment(self, env):
        env.set("TRITON_DIR", self.spec.prefix.lib)

