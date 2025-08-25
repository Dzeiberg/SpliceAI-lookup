from spliceai.__main__ import main as make_predictions
from SpliceAILookup.generate_annotations import main as generate_annotations
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Run SpliceAI Lookup tools.")
    parser.add_argument(
        "--gtf_path",
        required=False,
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
    # SpliceAI prediction args
    parser.add_argument("-I", metavar="input", help="path to the input VCF file")
    parser.add_argument("-O", metavar="output", help="path to the output VCF file")
    parser.add_argument(
        "-R",
        metavar="reference",
        required=True,
        help="path to the reference genome fasta file",
    )
    parser.add_argument(
        "-A",
        metavar="annotation",
        help='"grch37" (GENCODE V24lift37 canonical annotation file in '
        'package), "grch38" (GENCODE V24 canonical annotation file in '
        "package), or path to a similar custom gene annotation file",
    )
    parser.add_argument(
        "-D",
        metavar="distance",
        default=50,
        type=int,
        choices=range(0, 5000),
        help="maximum distance between the variant and gained/lost splice "
        "site, defaults to 50",
    )
    parser.add_argument(
        "-M",
        metavar="mask",
        default=0,
        type=int,
        choices=[0, 1],
        help="mask scores representing annotated acceptor/donor gain and "
        "unannotated acceptor/donor loss, defaults to 0",
    )
    args = parser.parse_args()
    if args.gtf_path is None and args.A is None:
        raise ValueError(
            "Either have to pass the gencode gtf filepath (or version, e.g., v47) to gtf_path or pass the path to the SpliceAI annotation file to A"
        )
    annotation_filepath = Path(args.A) if args.A else None
    gtf_path = (
        Path(args.gtf_path)
        if args.gtf_path is not None and Path(args.gtf_path).is_file()
        else args.gtf_path
    )
    if annotation_filepath is None:
        annotation_filepath = Path(
            generate_annotations(
                gtf_path=gtf_path,
                mane_url=args.mane_url,
                mane_file=args.mane_file,
                db_name=args.db_name,
                gtf_id_field=args.gtf_id_field,
                save_dir=args.save_dir,
            )
        )
    make_predictions(
        I=args.I, O=args.O, R=args.R, A=annotation_filepath, D=args.D, M=args.M
    )


if __name__ == "__main__":
    main()
