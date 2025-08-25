import argparse
from SpliceAILookup.src.convert_gtf_to_SpliceAI_input import generate
from pathlib import Path
import urllib.request


def download_if_necessary(gtf_gz_path, save_dir=None):
    """
    Downloads the GTF file if the provided path is a URL.
    """

    # if the file is local and exists, return the path
    local_gtf_gz_path = Path(gtf_gz_path)
    if local_gtf_gz_path.exists():
        return local_gtf_gz_path.resolve()
    # if the value is a gencode version id (e.g., v47), construct the URL
    if save_dir is None:
        save_dir = Path(__file__).parents[1] / "data" / "gencode"
    else:
        save_dir = Path(save_dir)
    save_dir.mkdir(parents=True, exist_ok=True)
    if gtf_gz_path[0] == "v" and gtf_gz_path[1:].isdigit():
        # If the path is a version number, construct the GTF file path based on the version
        download_url = f"ftp://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_{gtf_gz_path[1:]}/gencode.{gtf_gz_path}.annotation.gtf.gz"
    elif (
        local_gtf_gz_path.parents[1]
        in {
            "ftp://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human",
            "https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human",
        }
        and local_gtf_gz_path.suffix == ".gz"
    ):
        download_url = local_gtf_gz_path
    else:
        raise ValueError(
            f"Invalid GTF path: {gtf_gz_path}. It should be a URL or a version number (e.g., v47)."
        )
    save_filepath = save_dir / Path(download_url).name
    print(f"Downloading GTF file from {download_url} to {save_filepath}")
    urllib.request.urlretrieve(str(download_url), save_filepath)
    print("Download complete.")
    return save_filepath.resolve()


def parse_args():
    parser = argparse.ArgumentParser(description="Generate annotations for SpliceAI.")
    parser.add_argument(
        "--gtf_path",
        required=True,
        help="Path to the GTF file. If url is provided, it will be downloaded. If local file, it will be used directly. If version number, the gencode version will be used (e.g., v47).",
    )
    parser.add_argument(
        "--mane_url",
        default="https://ftp.ncbi.nlm.nih.gov/refseq/MANE/MANE_human/release_1.4",
        help="URL to the MANE release.",
    )
    parser.add_argument(
        "--mane_file",
        default="MANE.GRCh38.v1.4.summary.txt.gz",
        help="Filename for the MANE summary.",
    )
    parser.add_argument(
        "--db_name", default="homo_sapiens_core_114_38", help="Database name."
    )

    parser.add_argument(
        "--gtf_id_field", default="transcript_id", help="GTF ID field to use."
    )
    parser.add_argument(
        "--save_dir",
        default=Path(__file__).parents[1] / "data" / "gencode",
        help="Path to save annotation files",
    )

    args = parser.parse_args()
    return args


def main(**kwargs):
    if len(kwargs):
        args = argparse.Namespace(**kwargs)
    else:
        args = parse_args()

    fullpath = download_if_necessary(args.gtf_path, save_dir=args.save_dir)

    return generate(
        args.mane_url,
        args.mane_file,
        args.db_name,
        fullpath,
        gtf_id_field=args.gtf_id_field,
    )


if __name__ == "__main__":
    main()
