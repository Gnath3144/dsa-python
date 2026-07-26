from setuptools import setup, find_packages

setup(
    name="dsa_solutions_demo",
    version="1.0.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "pytest"
    ],
)
