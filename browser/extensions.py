import os
import json
import importlib.util


class ExtensionManager:
    def __init__(self, browser):
        self.browser = browser

        self.extensions = []

    def load_extensions(self):
        ext_dir = "extensions"

        if not os.path.exists(ext_dir):
            os.makedirs(ext_dir)

        for folder in os.listdir(ext_dir):
            path = os.path.join(ext_dir, folder)

            manifest_path = os.path.join(
                path,
                "manifest.json"
            )

            if not os.path.exists(manifest_path):
                continue

            with open(
                manifest_path,
                "r",
                encoding="utf-8"
            ) as f:

                manifest = json.load(f)

            main_file = manifest["main"]

            module_path = os.path.join(
                path,
                main_file
            )

            spec = importlib.util.spec_from_file_location(
                manifest["name"],
                module_path
            )

            module = importlib.util.module_from_spec(spec)

            spec.loader.exec_module(module)

            if hasattr(module, "load"):
                module.load(self.browser)

            self.extensions.append(module)

            print(
                f"Extensão carregada: "
                f"{manifest['name']}"
            )