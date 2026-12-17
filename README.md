# İki Kaplumbağa Launch Ödevi

Bu ROS 2 projesinde iki ayrı turtlesim simülatörü aynı anda çalıştırılmaktadır.

## Özellikler
- İki ayrı turtlesim simülatörü.
- kt1 ve kt2 namespace kullanımı.
- Her kaplumbağa için ayrı daire_param düğümü.
- Hızların komut satırından ayarlanması.
- Launch dosyası ile iki simülatörün birlikte başlatılması.

## Derleme

```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

## Çalıştırma

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

## Hızları Ayarlama

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=2.0 hiz2:=3.0
```

## Kullanılan Teknolojiler
- Ubuntu 22.04
- ROS 2 Humble
- Python
- turtlesim
