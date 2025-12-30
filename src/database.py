import string
import random


class Database:
    def __init__(self):
        self._store = {}
        self._loaded_vars = set()
        self._initialize_defaults()

    def _initialize_defaults(self):
        for letter in string.ascii_uppercase:
            self._store[letter] = random.randint(1, 100)

    def reset(self):
        self._store.clear()
        self._loaded_vars.clear()
        self._initialize_defaults()
        print("Database reset to initial state.")

    def read(self, var_name: str):
        if var_name in self._store:
            self._loaded_vars.add(var_name)
            return self._store[var_name]
        return None

    def write(self, var_name: str, value):
        if isinstance(value, str):
            if value.lower() == 'true':
                value = True
            elif value.lower() == 'false':
                value = False
            elif value.replace('.', '', 1).isdigit():
                value = float(value) if '.' in value else int(value)

        self._store[var_name] = value
        self._loaded_vars.add(var_name)
        return value

    def get_context(self) -> dict:
        return {k: v for k, v in self._store.items() if k in self._loaded_vars}

    def is_loaded(self, var_name: str) -> bool:
        return var_name in self._loaded_vars

    def exists(self, var_name: str) -> bool:
        return var_name in self._store
