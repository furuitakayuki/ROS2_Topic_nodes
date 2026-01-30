from setuptools import find_packages, setup

package_name = 'ros2_topic_nodes'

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
    maintainer='ros',
    maintainer_email='ros@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        	'publisher_test = ros2_topic_nodes.publisher_test:main',
		'subscriber_test = ros2_topic_nodes.subscriber_test:main',
		'key_publisher = ros2_topic_nodes.key_publisher:main',
		'key_subscriber = ros2_topic_nodes.key_subscriber:main',
        ],
    },
)
