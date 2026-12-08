from setuptools import setup

setup(
    name='my_image_subscriber',
    version="0.1.0",
    packages=['my_image_subscriber'],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/my_image_subscriber"]),
        ("share/my_image_subscriber", ["package.xml"]),
    ],
    install_requires=["setuptools"],
    entry_points={"console_scripts": ['image_subscriber = my_image_subscriber.image_subscriber:main']},
)
