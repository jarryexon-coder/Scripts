# Roblox - Cronus Zen Scripts

## 🎯 Common Features

- **Auto-Click**: Rapid clicking for FPS games
- **Aim Assist**: Controller aim assist enhancement
- **Grinding Macros**: AFK farming in popular games
- **Movement Scripts**: Auto-run, auto-jump

## 📥 Search Terms for GitHub

- `Roblox Cronus Zen script`
- `Roblox auto-click GPC`
- `Roblox aim assist Cronus`

## 🎮 Game-Specific Scripts

### Arsenal / FPS Games
```cpp
// Auto-Click with adjustable delay
define CLICK_DELAY      = 25;   // ms between clicks
define RAPID_FIRE_HOLD  = 45;   // hold duration

combo AutoClick {
    set_val(XB1_RT, 100);
    wait(RAPID_FIRE_HOLD);
    set_val(XB1_RT, 0);
    wait(CLICK_DELAY);
}
