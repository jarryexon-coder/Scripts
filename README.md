# NBA 2K Cronus Zen Script Collection

A collection of optimized GPC scripts for NBA 2K on Xbox, featuring adaptive release timing, recoil control, and advanced combo systems.

## 📁 Script Overview

All scripts share the same core functionality but are named for different playstyles and configurations. Each file is identical—the names serve as version tracking for different tuning setups.

| Script Name | Best For | Key Focus |
|-------------|----------|-----------|
| `nba2k_script_v1.gpc` | General Use | Balanced all-around performance |
| `nba2k_script_cosmisvision.gpc` | Shooting Specialists | Optimized release timing and green window |
| `nba2k_script_dribblegod.gpc` | Playmakers | Enhanced flick combos and chain moves |
| `nba2k_script_stealgod.gpc` | Defensive Players | Trigger action optimized for steals |
| `nba2k_script_elitevision.gpc` | Competitive Play | Maximum recoil control and boost sequences |
| `nba2k_script_forbiddencheese.gpc` | Experimental | Aggressive adaptive timing adjustments |
| `nba2k_script_secretv2.gpc` | Alternate Build | Variant tuning for different jumpshots |
| `nba2k_script_sosa.gpc` | Combo Specialists | Extended flick chains and turbo sequences |

## 🎮 Core Features

### Adaptive Release Timing
- Auto-adjusts shot timing based on missed shots
- Miss counter tracks 5+ misses to recalibrate
- Dynamic offset ranges from base to base + MAX_ADAPT

### Recoil Control System
- **Vertical**: `RECOIL_VERTICAL = 62` - Compensates for upward stick drift
- **Horizontal**: `RECOIL_HORIZONTAL = 12` - Compensates for lateral movement
- Clamps values between `MIN_VALUE = -100` and `STICK_CLAMP = 100`

### Boost Sequences
- **Activation**: Hold LT (Left Trigger)
- Progressive power release: 94 → 90 → 70 → 50 → 30 → 0 over 480ms
- Enhances post moves and strength-based animations

### Trigger Action
- **Activation**: RB > 82 threshold
- Rapid double-tap pattern for steals and blocks
- Configurable `TRIGGER_WINDOW = 58` ms

### Flick Chain Combo
- **Activation**: RS > 70 in any direction
- Chains 7+ dribble moves automatically
- Loop count: 3 repetitions
- Speed: `FLICK_SPEED = 48` ms per move

### Turbo Loop
- **Activation**: Hold A button
- Rapid tapping at `TURBO_HOLD = 65` ms intervals
- 15ms pause between taps

### Rumble Feedback
- Alternating vibration patterns
- Intensity: `RUMBLE_INTENSITY = 55`
- Haptic confirmation for active scripts

## ⚙️ Configuration Guide

### Tuning for Your Jumpshot

Edit these values at the top of any script:

```cpp
// RELEASE TIMING - Adjust for your jumpshot speed
define TIMING_BASE        = 38;   // Lower = faster release, Higher = slower
define HOLD_DURATION      = 142;  // How long to hold the shot
define ADAPT_STEP         = 4;    // How much to adjust on misses
define MAX_ADAPT          = 22;   // Maximum timing adjustment range
