import urllib.request
import json

def download_args_json(json_url='https://raw.githubusercontent.com/pinellolab/CRISPResso2/master/CRISPResso2/args.json', json_file_name='args.json'):
    with urllib.request.urlopen(json_url) as fh:
        response = fh.read().decode('utf-8')
        with open(json_file_name, 'w') as f:
            f.write(response)
    

def parse_downloaded_json(args_file_path='args.json'):
    
    try:
        with open(args_file_path, 'r') as file:
            args_data = json.load(file)
        return args_data
    except FileNotFoundError:
        print(f"Args.json file was not found in directory.")
        return None
    except json.JSONDecodeError:
        print(f"There was an error parsing {args_file_path}.")
        return None

if __name__ == '__main__':
    download_args_json()
    print(parse_downloaded_json())
   