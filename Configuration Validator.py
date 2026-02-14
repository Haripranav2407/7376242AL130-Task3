config = {
    "host": "localhost",
    "port": 8080,
    "debug": True,
    "timeout": 30
}
required_keys = {"host", "port", "debug"}
config_keys = set(config.keys())
missing_keys = required_keys - config_keys
extra_keys = config_keys - required_keys
print("Missing keys:", missing_keys)
print("Extra keys:", extra_keys)