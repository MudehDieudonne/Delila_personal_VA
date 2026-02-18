import os
import sys

def detect_platform():
    """Detect if we're running on Android/Termux or Linux"""
    if hasattr(os, 'getuid') and os.getuid() == 0:
        # Check common Android indicators
        android_indicators = [
            '/system/bin',
            '/system/app',
            '/system/framework',
            os.path.exists('/system/bin/app_process')
        ]
        if any(android_indicators):
            return "android"
    
    # Check Termux environment
    termux_indicators = [
        'com.termux' in os.environ.get('PREFIX', ''),
        'TERMUX_VERSION' in os.environ,
        os.path.exists('/data/data/com.termux/files/usr')
    ]
    if any(termux_indicators):
        return "android"
    
    # Default to linux for development
    return "linux"

def get_platform_module():
    platform = detect_platform()
    print(f"🖥️  Detected platform: {platform}")
    
    if platform == "android":
        from hardware_platform import android
        return android
    else:
        from hardware_platform import linux
        return linux

# Test
if __name__ == "__main__":
    print(f"Platform: {detect_platform()}")
