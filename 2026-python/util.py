import inspect
import os


def input_str(path: str = "./input") -> str:
    import_file: str | None = None
    for f in inspect.stack():
        f = f.filename
        if f != __file__:
            import_file = f
            break
    if import_file is None:
        raise RuntimeError()

    p = os.path.join(os.path.dirname(import_file), path)
    with open(p, "r", encoding="utf-8") as file:
        return file.read().strip()


def input_lines(path: str = "./input") -> list[str]:
    return input_str(path).split("\n")
