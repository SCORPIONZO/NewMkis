import copy
import json
import os


# Configuration management
class ConfigManager:
    def __init__(self):
        self.config_path = os.path.join(os.path.expanduser("~"), "OnCamLogs", "config.json")
        self.default_config = {
            "cameras": {
                "camera1": {
                    "ip": "192.168.1.68",
                    "port": 80,
                    "username": "admin",
                    "password": "12qwaszx",
                    "rtsp_port": 554,
                    "stream_path": "/stream1"
                },
                "camera2": {
                    "ip": "192.168.1.108",
                    "port": 80,
                    "username": "admin",
                    "password": "12qwaszx",
                    "rtsp_port": 554,
                    "stream_path": "/stream1"
                },
                "pan_tilt": {
                    "ip": "192.168.1.115",
                    "port": 9761
                }
            },
            "display": {
                "crosshair_enabled": False,
                "ptz_panels_visible": False,
                "invert_tilt": True
            },
            "controls": {
                "speed_change_delay": 0.2,
                "zoom_delay": 0.02
            }
        }
        self.config = self.load_config()

    def merge_config(self, base_config, override_config):
        """Recursively merge user config into defaults without sharing nested state."""
        merged_config = copy.deepcopy(base_config)
        for key, value in override_config.items():
            if isinstance(value, dict) and isinstance(merged_config.get(key), dict):
                merged_config[key] = self.merge_config(merged_config[key], value)
            else:
                merged_config[key] = value
        return merged_config

    def load_config(self):
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    # Merge with default config to ensure all nested keys exist
                    return self.merge_config(self.default_config, config)
            else:
                return self.save_config(copy.deepcopy(self.default_config))
        except Exception as e:
            print(f"Error loading config: {e}")
            return copy.deepcopy(self.default_config)

    def save_config(self, config=None):
        try:
            config_to_save = copy.deepcopy(config if config is not None else self.config)
            os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(config_to_save, f, indent=4)
            self.config = config_to_save
            return self.config
        except Exception as e:
            print(f"Error saving config: {e}")
            return copy.deepcopy(self.default_config)

    def get_camera_config(self, camera_key):
        return self.config["cameras"].get(camera_key, {})

    def get_display_config(self):
        return self.config["display"]

    def get_controls_config(self):
        return self.config["controls"]


# Global config manager
config_manager = ConfigManager()
