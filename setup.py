from setuptools import setup
import setuptools
setup(name='palmerpenguins',
      version='0.1.4',
      url="https://github.com/mcnakhaee/palmerpenguins",
      description="A python package for the palmer penguins dataset ",
      long_description=open('DESCRIPTION.rst').read(),
      author='Muhammad Chenariyan Nakhaee',
      author_email='mcnakhaee@gmail.com',
      packages = ['palmerpenguins', 'palmerpenguins.data'],
      install_requires=['pandas', 'numpy', 'importlib_resources'],
      include_package_data=True,
      package_data={'': ['data/*.csv']},
      )
