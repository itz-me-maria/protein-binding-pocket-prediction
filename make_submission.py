from pathlib import Path
import pandas as pd


def create_submission():

    project_path = Path(__file__).resolve().parent
    prediction_path = project_path / "predictions"

    submission_rows = []


    for protein_folder in sorted(prediction_path.iterdir()):

        if not protein_folder.is_dir():
            continue

        protein_id = protein_folder.name.replace("_protein", "")

        residue_file = protein_folder / f"{protein_folder.name}.pdb_residues.csv"

    
        if not residue_file.exists():
            submission_rows.append({
                "id": protein_id,
                "prediction": ""
            })
            continue

        residues = pd.read_csv(residue_file)

        residues.columns = residues.columns.str.strip()

        pocket_one = residues[residues["pocket"] == 1]

        predicted_residues = []

        for _, row in pocket_one.iterrows():
            residue = f"{str(row['chain']).strip()}_{str(row['residue_label']).strip()}"
            predicted_residues.append(residue)

        submission_rows.append({
            "id": protein_id,
            "prediction": " ".join(predicted_residues)
        })

    submission = pd.DataFrame(submission_rows)

    submission["id"] = submission["id"].astype(int)
    submission = submission.sort_values("id")

    output_file = project_path / "submission.csv"
    submission.to_csv(output_file, index=False)

    print(f"Submission file saved to: {output_file}")


if __name__ == "__main__":
    create_submission()