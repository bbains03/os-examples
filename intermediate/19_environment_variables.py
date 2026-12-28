import os

os.environ["OS_EXAMPLES_MODE"] = "learning"

pull_environ = os.getenv("OS_EXAMPLES_MODE")

print(pull_environ)

del os.environ["OS_EXAMPLES_MODE"]

print(os.getenv("OS_EXAMPLES_MODE"))

