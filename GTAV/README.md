# GTA V - Cronus Zen Scripts

## 🎯 Common Features

- **AFK Grinding**: Nightclub, bunker, and businesses
- **Cayo Perico Macros**: Solo heist automation
- **Car Meet AFK**: LSCM reputation farming
- **Anti-Idle**: Prevent being kicked
- **Rapid Fire**: MK2 weapons optimization

## 📥 Search Terms for GitHub

- `GTA V AFK script Cronus`
- `GTA Cayo Perico macro`
- `GTA car meet AFK Zen`

## 🛍️ AFK Business Grinding

```cpp
// Nightclub Popularity
combo NightclubAFK {
    set_val(PS4_L3, 100);
    wait(500);
    set_val(PS4_L3, 0);
    wait(1200000);  // 20 minutes
}

// Bunker Research
combo BunkerAFK {
    set_val(PS4_R3, 100);
    wait(250);
    set_val(PS4_R3, 0);
    wait(1500000);  // 25 minutes
}
