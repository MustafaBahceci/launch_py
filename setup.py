from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'launch_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mustafa',
    maintainer_email='printfmuba@gmail.com',
    description='Iki kaplumbaga launch odevi',
    license='MIT',
    entry_points={
        'console_scripts': [
            'daire_param = launch_py.daire_param:main',
        ],
    },
)
