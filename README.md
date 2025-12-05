# negative-bell-labs
iykyk


# Flick Meme Sound Trigger

Gesture-controlled meme sound effects using Flick Large board and Raspberry Pi.

## Hardware
- Raspberry Pi 4
- Flick Large gesture board
- Android phone (sound playback)

## Setup

### Raspberry Pi
```bash
git clone https://github.com/YOUR_USERNAME/flick-meme-trigger.git
cd flick-meme-trigger

# Install Flick software (if not already installed)
cd ~
git clone https://github.com/PiSupply/Flick.git
cd Flick/flick
sudo python3 setup.py install
cd ~/flick-meme-trigger

# Install dependencies
pip3 install requests --break-system-packages

# Configure
nano config.json              # Set phone IP
nano gesture-sound-map.json   # Map gestures to sounds

# Run
python3 flick-meme-trigger.py
```

## Configuration

### config.json
```json
{
  "phone_ip": "192.168.0.112",
  "phone_port": 8080
}
```

### gesture-sound-map.json
Map gestures to sound filenames (without .mp3 extension).
Set to `null` to disable gesture.

Example:
```json
{
  "flick": {
    "west": "airhorn",
    "east": "crickets",
    "north": null,
    "south": null
  }
}
```

## Available Gestures

### Flick
- `west` - Flick left
- `east` - Flick right
- `north` - Flick up
- `south` - Flick down
- `center` - Flick from center

### Airwheel
- `clockwise` - Rotate clockwise
- `counterclockwise` - Rotate counter-clockwise

### Tap
- `north`, `south`, `east`, `west`, `center` - Tap in direction

### Double Tap
- `north`, `south`, `east`, `west`, `center` - Double tap in direction

### Touch
- `north`, `south`, `east`, `west`, `center` - Touch in direction

## Phone Setup
See PHONE_SETUP.md