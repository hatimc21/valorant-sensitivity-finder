# monitor_info.py
from screeninfo import get_monitors

class Monitor:
    """A simple class to hold monitor details."""
    def __init__(self, name, width, height, width_mm, height_mm):
        self.name = name
        self.width = width
        self.height = height
        self.width_mm = width_mm
        self.height_mm = height_mm

    @property
    def size_inches(self):
        """Calculates the diagonal size in inches."""
        if self.width_mm and self.height_mm:
            diagonal_mm = (self.width_mm**2 + self.height_mm**2)**0.5
            return diagonal_mm / 25.4
        return None

    def __str__(self):
        """String representation of the monitor."""
        size_str = f"{self.size_inches:.1f}\"" if self.size_inches else "Size N/A"
        return f"{self.name} ({self.width}x{self.height}) - {size_str}"

def get_connected_monitors():
    """Detects all connected monitors and returns them as a list of Monitor objects."""
    monitors_list = []
    for i, m in enumerate(get_monitors()):
        # screeninfo might not provide a name, so we create a default one.
        name = m.name if hasattr(m, 'name') and m.name else f"Monitor {i+1}"
        monitor = Monitor(name, m.width, m.height, m.width_mm, m.height_mm)
        monitors_list.append(monitor)
    return monitors_list

if __name__ == '__main__':
    # This part allows you to test this file directly
    print("Testing monitor detection...")
    monitors = get_connected_monitors()
    if not monitors:
        print("No monitors detected.")
    else:
        for monitor in monitors:
            print(f" - {monitor}")