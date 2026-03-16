from setuptools import find_packages, setup

package_name = 'learning_parameter'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ithaca',
    maintainer_email='ithaca@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'param_declare = learning_parameter.param_declare:main',
            'param_object_detect = learning_parameter.param_object_detect:main',
        ],
    },
)
