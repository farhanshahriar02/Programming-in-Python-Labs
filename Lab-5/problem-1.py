
resources = [
    [101, "Laptop", "Electronics", 8],
    [102, "Projector", "Electronics", 0],
    [103, "Whiteboard", "Classroom", 5],
    [104, "Microphone", "Audio", 3],
    [105, "Camera", "Electronics", 2]
]


def display_resources(resources):
    if len(resources) == 0:
        print("No resources available.")
        return

    for resource in resources:
        print("ID:", resource[0])
        print("Name:", resource[1])
        print("Category:", resource[2])
        print("Available Quantity:", resource[3])
        print("------------------------")


def search_by_category(resources, category):
    found = False

    for resource in resources:
        if resource[2].lower() == category.lower():
            print(resource)
            found = True

    if not found:
        print("No resource found in this category.")


def find_unavailable(resources):
    found = False

    for resource in resources:
        if resource[3] == 0:
            print("Unavailable Resource:", resource[1])
            found = True

    if not found:
        print("All resources are available.")



print("=== All Resources ===")
display_resources(resources)

print("\n=== Search by Category ===")
search_by_category(resources, "Electronics")

print("\n=== Unavailable Resources ===")
find_unavailable(resources)
