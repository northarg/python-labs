FROM ros:humble-ros-base

RUN apt-get update && apt-get install -y --no-install-recommends \
    git python3-colcon-common-extensions python3-numpy python3-opencv \
    ros-humble-cv-bridge ros-humble-image-view ros-humble-rosbag2-storage-default-plugins \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /ros2_ws
COPY ros2_ws/src/ src/
RUN . /opt/ros/humble/setup.sh && colcon build --packages-select my_radar_pkg my_image_subscriber
