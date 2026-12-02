"""Explore union, intersection, difference, and symmetric difference."""
frontend = {"HTML", "CSS", "JavaScript"}
backend = {"Python", "SQL", "JavaScript"}

print("Frontend:", frontend)
print("Backend:", backend)
print("All skills:", frontend | backend)
print("Shared skills:", frontend & backend)
print("Frontend only:", frontend - backend)
print("Different skills:", frontend ^ backend)
