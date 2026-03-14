def decorator(func):
    def wrapper(*args, **kwargs):    # this is a wrapper function
        print("hello bro.....how are you")
        return func(*args, **kwargs)
    return wrapper


# use this syntax to decorate a function... & all set
@decorator
def sum(a,b):
    return a + b

print(sum(7,8))
    


