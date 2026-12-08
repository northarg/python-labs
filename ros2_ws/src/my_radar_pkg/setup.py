from setuptools import setup

setup(
    name='my_radar_pkg',
    version="0.1.0",
    packages=['my_radar_pkg'],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/my_radar_pkg"]),
        ("share/my_radar_pkg", ["package.xml"]),
    ],
    install_requires=["setuptools"],
    entry_points={"console_scripts": ['radar_publisher = my_radar_pkg.radar_publisher:main', 'radar_subscriber = my_radar_pkg.radar_subscriber:main']},
)
