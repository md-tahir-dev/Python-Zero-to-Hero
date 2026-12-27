# Generate numbers from 10 down to 1, with a difference of 4 (so: 10, 6, 2).
# For each number, calculate its square and cube.
# Display their addition (square + cube).
# Print results in a table format.
print(f"Number\t\tSquare\t\tCube\t\tAddition")
for i in range(10,1,-4):
    square=i*i
    cube=i*i*i
    add=square+cube
    print(f"{i}\t\t{square}\t\t{cube}\t\t{add}")