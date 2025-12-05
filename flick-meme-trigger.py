#!/usr/bin/env python3
import time
import requests
import json
import signal
import sys
import os

# Flick library
try:
    from flicklib import flick
except ImportError:
    print("Error: flicklib not found. Install Flick software first.")
    sys.exit(1)

# Load configs
script_dir = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(script_dir, 'config.json')) as f:
    config = json.load(f)

with open(os.path.join(script_dir, 'gesture-sound-map.json')) as f:
    gesture_map = json.load(f)

PHONE_IP = config['phone_ip']
PHONE_PORT = config.get('phone_port', 8080)

def trigger_sound(sound_name):
    """Send HTTP request to phone to play sound"""
    if sound_name is None:
        return
    
    try:
        url = f"http://{PHONE_IP}:{PHONE_PORT}/play/{sound_name}"
        response = requests.get(url, timeout=2)
        if response.status_code == 200:
            print(f"✓ Playing: {sound_name}")
        else:
            print(f"✗ Failed: {sound_name} (Status {response.status_code})")
    except requests.exceptions.ConnectionRefusedError:
        print(f"✗ Phone not reachable at {PHONE_IP}:{PHONE_PORT}")
    except requests.exceptions.Timeout:
        print(f"✗ Timeout connecting to phone")
    except Exception as e:
        print(f"✗ Error: {e}")

@flick.flick()
def flick_gesture(start, finish):
    """Detect flick gestures"""
    direction = finish[0]
    sound = gesture_map.get('flick', {}).get(direction)
    if sound:
        print(f"Flick {direction.upper()}")
        trigger_sound(sound)

@flick.airwheel()
def airwheel(delta):
    """Circular gesture"""
    if delta > 5:
        sound = gesture_map.get('airwheel', {}).get('clockwise')
        if sound:
            print("Airwheel CLOCKWISE")
            trigger_sound(sound)
    elif delta < -5:
        sound = gesture_map.get('airwheel', {}).get('counterclockwise')
        if sound:
            print("Airwheel COUNTER-CLOCKWISE")
            trigger_sound(sound)

@flick.tap()
def tap(position):
    """Single tap"""
    sound = gesture_map.get('tap', {}).get(position[0])
    if sound:
        print(f"Tap {position[0].upper()}")
        trigger_sound(sound)

@flick.double_tap()
def double_tap(position):
    """Double tap"""
    sound = gesture_map.get('double_tap', {}).get(position[0])
    if sound:
        print(f"Double Tap {position[0].upper()}")
        trigger_sound(sound)

@flick.touch()
def touch(position):
    """Touch"""
    sound = gesture_map.get('touch', {}).get(position[0])
    if sound:
        print(f"Touch {position[0].upper()}")
        trigger_sound(sound)

def signal_handler(sig, frame):
    print('\n\nShutting down...')
    sys.exit(0)

def print_active_gestures():
    """Display currently mapped gestures"""
    print("\nActive Gesture Mappings:")
    print("-" * 50)
    
    for gesture_type, mappings in gesture_map.items():
        active = {k: v for k, v in mappings.items() if v is not None}
        if active:
            print(f"\n{gesture_type.upper()}:")
            for direction, sound in active.items():
                print(f"  {direction:15} → {sound}")
    
    print("-" * 50)

def main():
    signal.signal(signal.SIGINT, signal_handler)
    
    print("=" * 50)
    print("FLICK MEME SOUND TRIGGER")
    print("=" * 50)
    print(f"Target: {PHONE_IP}:{PHONE_PORT}")
    print_active_gestures()
    print("\nPress Ctrl+C to exit")
    print("=" * 50 + "\n")
    
    while True:
        time.sleep(0.1)

if __name__ == '__main__':
    main()