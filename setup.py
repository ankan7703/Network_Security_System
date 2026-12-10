from setuptools import setup, find_packages
from typing import List

def get_requirements() -> List[str]:
    """ This function will return the list of requirements """
    requirements_lst: List[str] = []
    try:
        with open("requirements.txt") as file:
            lines = file.readlines()
            for line in lines:
                requirements = line.strip()
                if requirements and requirements!= '-e .':
                    requirements_lst.append(requirements)
    except FileNotFoundError:
        print("requirements.txt file not found.")
    return requirements_lst

setup(
    name="Network-Security-System",
    version="0.1.0",
    author="Ankan Paul",
    author_email="paulankan1001@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)