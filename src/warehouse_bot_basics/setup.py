from setuptools import find_packages, setup

package_name = 'warehouse_bot_basics'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='gjh',
    maintainer_email='gjh@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "test_node = warehouse_bot_basics.my_first_node:main",
            "draw_circle = warehouse_bot_basics.first_publisher:main",
            "robot_status_publisher = warehouse_bot_basics.robot_status_publisher:main",
            "robot_status_subscriber = warehouse_bot_basics.robot_status_subscriber:main",
        ],
    },
)
