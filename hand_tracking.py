# -*- coding: utf-8 -*-
"""
实时手部追踪程序
====================
功能：调用电脑摄像头，实时检测并追踪手部21个骨骼关键点

依赖库安装：
    pip install opencv-python
    pip install mediapipe

使用说明：
    - 程序会自动打开默认摄像头
    - 画面会进行镜像翻转，方便用户像照镜子一样操作
    - 按 'q' 键退出程序
"""

import os
import urllib.request
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


def download_model(model_path):
    """下载 MediaPipe 手部追踪模型"""
    if not os.path.exists(model_path):
        print("正在下载手部追踪模型...")
        url = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
        urllib.request.urlretrieve(url, model_path)
        print("模型下载完成")


def main():
    """
    主函数：初始化摄像头、创建手部追踪对象、运行主循环
    """
    # =============================================
    # 第一步：初始化 MediaPipe 手部追踪模块
    # =============================================
    # MediaPipe 提供了预训练的手部检测和追踪模型
    # num_hands=1 表示最多追踪1只手，可以调整为更多
    model_path = "hand_landmarker.task"
    download_model(model_path)

    base_options = python.BaseOptions(model_asset_path=model_path)
    options = vision.HandLandmarkerOptions(
        base_options=base_options,
        running_mode=vision.RunningMode.VIDEO,
        num_hands=2
    )
    detector = vision.HandLandmarker.create_from_options(options)

    # =============================================
    # 第二步：打开电脑默认摄像头
    # =============================================
    # 0 表示默认摄像头，如果有多个摄像头可以更改索引
    cap = cv2.VideoCapture(0)

    # 检查摄像头是否成功打开
    if not cap.isOpened():
        print("错误：无法打开摄像头，请检查摄像头连接或索引是否正确")
        return

    print("程序已启动，按 'q' 键退出程序")

    # =============================================
    # 第三步：主循环 - 实时处理视频流
    # =============================================
    frame_idx = 0
    while True:
        # 3.1 从摄像头读取每一帧图像
        ret, frame = cap.read()

        # 如果读取失败，跳过当前迭代
        if not ret:
            print("警告：无法读取摄像头画面")
            continue

        # 3.2 镜像翻转图像（水平翻转）
        # 这样画面就像照镜子一样，用户左右手的动作会自然对应
        frame = cv2.flip(frame, 1)

        # 3.3 将图像从 BGR 格式转换为 RGB 格式，并创建 MediaPipe 图像对象
        # MediaPipe 需要 RGB 格式的图像进行手部检测
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)

        # 3.4 使用 MediaPipe 进行手部检测和追踪
        # detect_for_video() 需要帧时间戳参数，用于视频流模式
        results = detector.detect_for_video(mp_image, frame_idx)
        frame_idx += 1

        # 3.5 绘制手部关键点和连接线
        if results.hand_landmarks and results.handedness:
            # 定义左右手对应的颜色 (BGR格式)
            # 左手：青色 (255, 255, 0)  右手：黄色 (0, 255, 255)
            handedness_list = results.handedness
            # 确保 hand_landmarks 和 handedness 长度一致
            for idx, (hand_landmarks, handedness) in enumerate(zip(results.hand_landmarks, handedness_list)):
                # 调试：查看 handedness 结构
                print(f"handedness type: {type(handedness)}")
                print(f"handedness: {handedness}")
                # 根据左右手选择颜色
                try:
                    hand_label = handedness.category_name
                except AttributeError:
                    try:
                        hand_label = handedness.name
                    except AttributeError:
                        hand_label = "Unknown"
                if hand_label == "Left":
                    keypoint_color = (255, 255, 0)   # 青色 - 左手
                    line_color = (255, 255, 0)
                else:
                    keypoint_color = (0, 255, 255)   # 黄色 - 右手
                    line_color = (0, 255, 255)

                # 绘制手部关键点
                for landmark in hand_landmarks:
                    x = int(landmark.x * frame.shape[1])
                    y = int(landmark.y * frame.shape[0])
                    cv2.circle(frame, (x, y), 6, keypoint_color, -1)

                # 绘制手部连接线
                hand_connections = [
                    (0, 1), (1, 2), (2, 3), (3, 4),
                    (0, 5), (5, 6), (6, 7), (7, 8),
                    (0, 9), (9, 10), (10, 11), (11, 12),
                    (0, 13), (13, 14), (14, 15), (15, 16),
                    (0, 17), (17, 18), (18, 19), (19, 20),
                    (5, 9), (9, 13), (13, 17)
                ]
                for start_idx, end_idx in hand_connections:
                    start = hand_landmarks[start_idx]
                    end = hand_landmarks[end_idx]
                    start_x = int(start.x * frame.shape[1])
                    start_y = int(start.y * frame.shape[0])
                    end_x = int(end.x * frame.shape[1])
                    end_y = int(end.y * frame.shape[0])
                    cv2.line(frame, (start_x, start_y), (end_x, end_y), line_color, 2)

                # 在手腕关键点处显示手部标签
                wrist = hand_landmarks[0]
                wrist_x = int(wrist.x * frame.shape[1])
                wrist_y = int(wrist.y * frame.shape[0])
                label_text = "Left" if hand_label == "Left" else "Right"
                cv2.putText(frame, label_text, (wrist_x - 30, wrist_y - 20),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, keypoint_color, 2)

        # 3.6 在窗口中显示处理后的图像
        cv2.namedWindow('手部追踪', cv2.WINDOW_NORMAL)
        cv2.imshow('手部追踪', frame)

        # 3.7 检测按键事件
        # ord('q') 获取字符 'q' 的 ASCII 码值
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("用户按下 'q' 键，程序退出")
            break

    # =============================================
    # 第四步：清理资源
    # =============================================
    # 释放摄像头资源
    cap.release()
    # 关闭所有 OpenCV 创建的窗口
    cv2.destroyAllWindows()
    print("程序已关闭")


if __name__ == "__main__":
    main()
