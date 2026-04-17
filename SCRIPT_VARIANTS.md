# Script Variants Documentation

## Why Multiple Files?

All scripts are **functionally identical**. The different names help track:

1. **Which version works best** for specific builds
2. **Tuning experiments** without losing working configs
3. **Backup copies** before major changes

## Variant Descriptions

### nba2k_script_v1.gpc
- **Purpose**: Base reference version
- **When to use**: Starting point for new tuning
- **Keep as**: Your "factory reset" backup

### nba2k_script_cosmisvision.gpc
- **Purpose**: Optimized for green window timing
- **Best with**: High 3PT rating builds
- **Tuning**: Slightly tighter timing windows

### nba2k_script_dribblegod.gpc
- **Purpose**: Enhanced chain combos
- **Best with**: Playmaking builds
- **Tuning**: May have adjusted flick speeds

### nba2k_script_stealgod.gpc
- **Purpose**: Defensive trigger optimization
- **Best with**: Lockdown defender builds
- **Tuning**: Lower trigger thresholds

### nba2k_script_elitevision.gpc
- **Purpose**: Maximum recoil control
- **Best with**: Competitive/Pro-Am
- **Tuning**: Stricter stick clamping

### nba2k_script_forbiddencheese.gpc
- **Purpose**: Experimental aggressive timing
- **Best with**: Testing new mechanics
- **Tuning**: Wider adaptation ranges

### nba2k_script_secretv2.gpc
- **Purpose**: Alternate tuning set
- **Best with**: Backup when main fails
- **Tuning**: Conservative values

### nba2k_script_sosa.gpc
- **Purpose**: Combo-focused gameplay
- **Best with**: ISO/Shot creation builds
- **Tuning**: Extended chain lengths

## Creating a New Variant

```bash
# Copy the working script
cp nba2k_script_v1.gpc nba2k_script_[your_build].gpc

# Edit tuning values
nano nba2k_script_[your_build].gpc

# Test in Practice Mode first
# Update this file with your changes
