from setuptools import find_packages, setup

package_name = 'dum_e_teleop'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/demo.launch.py']),
        ('share/' + package_name + '/web', ['web/index.html']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='navidirteja',
    maintainer_email='311856937+navidirteja@users.noreply.github.com',
    description='Phone control for the Dum-E arm: a hold-to-jog web page, a jog node and a demo launch file.',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': ['jog_node = dum_e_teleop.jog_node:main'
        ],
    },
)
