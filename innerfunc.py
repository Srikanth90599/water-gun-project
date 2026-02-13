def outer():
    print("in outer function")

    def inner():
        print("in inner function")
    inner()
outer()
