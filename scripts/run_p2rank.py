from pathlib import Path
import subprocess


def run_p2rank():

    # Project folders
    project_path = Path(__file__).resolve().parent.parent
    p2rank_path = project_path / "p2rank_2.5.1" / "p2rank_2.5.1"
    protein_folder = project_path / "test"

    output_path = project_path / "predictions"
    output_path.mkdir(exist_ok=True)

    protein_files = sorted(protein_folder.glob("*.pdb"))

    print(f"Total proteins found: {len(protein_files)}")

    for index, protein in enumerate(protein_files, start=1):

        print(f"\n[{index}/{len(protein_files)}] Processing {protein.name}")

        java_command = [
            "java",
            "-cp",
            r"bin\p2rank.jar;bin\lib\*",
            "cz.siret.prank.program.Main",
            "predict",
            "-f",
            str(protein),
            "-o",
            str(output_path / protein.stem)
        ]

        process = subprocess.run(
            java_command,
            cwd=p2rank_path,
            capture_output=True,
            text=True
        )

        if process.returncode == 1:
            print("Prediction completed successfully.")
        else:
            print("Prediction failed.")
            print(process.stderr)


if __name__ == "__main__":
    run_p2rank()