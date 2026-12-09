import time

# This type of function is also called as sub-routine (Meaning, once we enter it, we do not exit it until its job is completed)
def function(caller: str):
    print(f"Function Started {caller}")
    time.sleep(2)
    print(f"Function Ended {caller}")

function("A")
function("B")