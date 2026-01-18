import yaml


def parse_yaml(file_path):
    with open(file_path, 'r') as file:
        data = yaml.safe_load(file)
        
    # Convert dictionary to readable text format for vector storage
    text_parts = []
    
    for key, value in data.items():
        if isinstance(value, list):
            # Format lists as comma-separated or bullet points
            formatted_value = ", ".join(str(item) for item in value)
            text_parts.append(f"{key.replace('_', ' ').title()}: {formatted_value}")
        else:
            # Format regular values
            text_parts.append(f"{key.replace('_', ' ').title()}: {value}")
    
    return "\n".join(text_parts)


if __name__ == "__main__":
    data = parse_yaml("data/k8s/oomkilled.yaml")
    print(data)