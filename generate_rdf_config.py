from shexer.shaper import Shaper
from shexer.consts import TURTLE, MIXED_INSTANCES, ALL_EXAMPLES
import argparse
from pathlib import Path
import pathlib

namespaces_dict = {"http://purl.org/dc/terms/": "dc",
                    "http://rdfs.org/ns/void#": "void",
                    "http://www.w3.org/2001/XMLSchema#": "xsd",
                    "http://www.w3.org/1999/02/22-rdf-syntax-ns#": "rdf",
                    "http://purl.org/pav/": "pav",
                    "http://www.w3.org/ns/dcat#": "dcat",
                    "http://xmlns.com/foaf/0.1/": "foaf",
                    "http://www.w3.org/2002/07/owl#": "owl",
                    "http://www.w3.org/2000/01/rdf-schema#": "rdfs",
                    "http://www.w3.org/2004/02/skos/core#": "skos",
                    }

def run(target_dir, raw_graph, namespaces):
    shaper = Shaper(raw_graph=raw_graph,
                    all_classes_mode=True,
                    input_format=TURTLE,
                    namespaces_dict=namespaces,
                    disable_exact_cardinality=False,
                    detect_minimal_iri=True,
                    examples_mode=ALL_EXAMPLES,
                    instances_report_mode=MIXED_INSTANCES)

    result = shaper.shex_graph(rdfconfig_directory=str(target_dir), # Set this property to some value to generate rdf-config files
                               verbose=True,
                               acceptance_threshold=0,
                               string_output=True)

    report_path = output_dir / Path("report.txt")
    with open(report_path, "w") as f:
        print(result, file=f)  # You can print anyhow the result as an str, combined with the schemas extracted.

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file")
    parser.add_argument(
        "-o",
        "--output_dir",
        type=Path,
        required=True,
        help="path to the output directory",
    )
    args = parser.parse_args()
    input_file = args.input_file
    output_dir = args.output_dir
    with open(input_file, "r") as f:
        raw_content = f.read()
    run(target_dir=output_dir,
        raw_graph=raw_content,
        namespaces=namespaces_dict)
