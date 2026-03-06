from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="rf-lab",
    version="1.0.0",
    author="RF Learning Lab",
    description="Hands-on curriculum for mastering RF and electromagnetism through implementation, visualization, and exploration",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Education",
        "Topic :: Scientific/Engineering :: Physics",
        "Topic :: Education",
    ],
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.20.0",
        "matplotlib>=3.5.0",
        "scipy>=1.7.0",
        "ipykernel>=6.0.0",
    ],
    keywords=[
        "rf",
        "electromagnetism",
        "maxwell",
        "ampere",
        "antenna",
        "waves",
        "education",
        "physics",
    ],
    include_package_data=True,
    zip_safe=False,
)
