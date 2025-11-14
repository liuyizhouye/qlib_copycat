import sys
import platform
import qlib
import fire
import pkg_resources
from pathlib import Path

QLIB_PATH = Path(__file__).absolute().resolve().parent.parent


class InfoCollector:
    """
    用户可以通过以下命令收集系统信息
    `cd scripts && python collect_info.py all`
    - 注意：请避免在包含`qlib`的项目文件夹中运行此脚本
    """

    def sys(self):
        """收集系统相关信息"""
        for method in ["system", "machine", "platform", "version"]:
            print(getattr(platform, method)())

    def py(self):
        """收集Python相关信息"""
        print("Python version: {}".format(sys.version.replace("\n", " ")))

    def qlib(self):
        """收集qlib相关信息"""
        print("Qlib version: {}".format(qlib.__version__))
        REQUIRED = [
            "setuptools",
            "wheel",
            "cython",
            "pyyaml",
            "numpy",
            "pandas",
            "mlflow",
            "filelock",
            "redis",
            "dill",
            "fire",
            "ruamel.yaml",
            "python-redis-lock",
            "tqdm",
            "pymongo",
            "loguru",
            "lightgbm",
            "gym",
            "cvxpy",
            "joblib",
            "matplotlib",
            "jupyter",
            "nbconvert",
            "pyarrow",
            "pydantic-settings",
            "setuptools-scm",
        ]

        for package in REQUIRED:
            version = pkg_resources.get_distribution(package).version
            print(f"{package}=={version}")

    def all(self):
        """收集所有信息"""
        for method in ["sys", "py", "qlib"]:
            getattr(self, method)()
            print()


if __name__ == "__main__":
    fire.Fire(InfoCollector)
