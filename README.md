# Universal AI Gesture Game Controller

A real-time AI-powered gesture controller that allows users to control games using hand gestures and index-finger directions through a webcam.

## Features

- Real-time hand tracking using MediaPipe
- Finger-based gesture recognition
- Index-finger direction detection
- UP / DOWN / LEFT / RIGHT movement
- Thumbs Up gesture for starting/resuming
- Fist gesture for stopping/pausing
- Direction smoothing
- Direction lock
- Gesture stability
- Multiple game profiles
- Keyboard-based game control
- Webcam-based interaction
- Clean real-time UI

## Supported Games

1. Subway Surfers
2. Chrome Dino
3. WASD Game

## Gesture Controls

| Gesture | Action |
|---|---|
| Thumbs Up | Start / Resume |
| Fist | Stop / Pause |
| Index Finger Up | UP |
| Index Finger Down | DOWN |
| Index Finger Left | LEFT |
| Index Finger Right | RIGHT |

## Project Architecture

```text
Camera
   ↓
MediaPipe Hand Tracking
   ↓
Gesture Recognition
   ↓
Gesture Stability
   ↓
Finger Direction Detection
   ↓
Direction Smoothing
   ↓
Direction Lock
   ↓
Game Controller
   ↓
Selected Game