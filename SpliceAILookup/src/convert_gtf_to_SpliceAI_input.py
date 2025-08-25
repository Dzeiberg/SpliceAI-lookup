from SpliceAILookup.src.generate_transcript_annotation_json import (
    generate_transcript_annotations,
)
from .convert_annotation_json_to_SpliceAI_annotation_input_format import (
    convert_json_to_spliceai_annotation_input,
)


def generate(
    mane_url_base,
    mane_summary_table_filename,
    ensembl_database,
    gtf_gz_path,
    gtf_id_field="transcript_id",
):
    """
    Generates transcript annotations and converts them to SpliceAI input format.

    Args:
        mane_url_base (str): Base URL for MANE summary table (e.g., "https://ftp.ncbi.nlm.nih.gov/refseq/MANE/MANE_human/release_1.4")
        mane_summary_table_filename (str): Filename of the MANE summary table (e.g., "MANE.GRCh38.v1.4.summary.txt.gz")
        ensembl_database (str): Name of the Ensembl database to use for canonical transcript IDs.
        gtf_gz_path (str): Path to the GTF file containing gene annotations.
        gtf_id_field (str): The field in the GTF file to use as the transcript ID. either "transcript_id" or "gene_id".
    """
    json_filepath = generate_transcript_annotations(
        mane_url_base, mane_summary_table_filename, ensembl_database, gtf_gz_path
    )

    annotations_filepath = convert_json_to_spliceai_annotation_input(
        annotation_json_path=json_filepath,
        gtf_id_field=gtf_id_field,
        gtf_gz_path=str(gtf_gz_path),
    )
    return annotations_filepath
