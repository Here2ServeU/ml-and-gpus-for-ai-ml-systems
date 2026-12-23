"""One guess, one correction. Follow it with a pencil."""
x, truth, weight, rate = 2.0, 10.0, 3.0, 0.1

guess = weight * x
error = guess - truth
push = error * x
print(f"forward: guess = {weight} x {x} = {guess}")
print(f"error:   {guess} - {truth} = {error}")
print(f"back:    push = {error} x {x} = {push}")
weight = weight - rate * push
print(f"adjust:  new weight = {weight:.1f}, new guess = {weight * x:.1f}")
