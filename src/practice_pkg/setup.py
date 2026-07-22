from setuptools import find_packages, setup

package_name = 'practice_pkg'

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
    maintainer='jadahk',
    maintainer_email='jadahk@naver.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "test_node = practice_pkg.test:main", #노드명 = 패키지명.파일명:함수명
            'move_publisher_node = practice_pkg.move_publisher:main',
            'turtle_pose_subscriber_node = practice_pkg.turtle_pose_subscriber:main',
            'continuous_finder_node = practice_pkg.continuous_finder:main',
        ],
    },
)
