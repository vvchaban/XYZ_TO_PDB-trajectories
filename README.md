# XYZ to PDB Converter

A Python script for converting XYZ trajectory files to PDB format. This tool supports both single structures and multi-frame trajectories, making it useful for molecular dynamics simulations and computational chemistry workflows.

## Features

- **Trajectory Support**: Convert multi-frame XYZ trajectories to PDB format with proper MODEL/ENDMDL blocks
- **Single Structure**: Convert individual XYZ structures to PDB format
- **Error Handling**: Robust parsing with error recovery for malformed lines
- **Element Formatting**: Proper PDB atom naming and element symbol formatting
- **Type Hints**: Full type annotations for better code maintainability
- **Convenience Functions**: Easy-to-use wrapper functions for common conversions

## Requirements

- Python 3.6+
- NumPy

## Installation

1. Clone or download the repository
2. Install NumPy if not already installed:
   ```bash
   pip install numpy
   ```

## Usage

### Command Line Usage

```python
from xyz_to_pdb import convert_xyz_to_pdb

# Convert a trajectory
convert_xyz_to_pdb("trajectory.xyz", "trajectory.pdb", "My Trajectory")

# Convert a single structure
converter = XYZToPDBConverter()
converter.convert_single_xyz_to_pdb("structure.xyz", "structure.pdb")
```

### Class-Based Usage

```python
from xyz_to_pdb import XYZToPDBConverter

converter = XYZToPDBConverter()

# For trajectories
converter.convert_trajectory("input.xyz", "output.pdb", "Custom Title")

# For single structures
converter.convert_single_xyz_to_pdb("input.xyz", "output.pdb", "Single Structure")
```

## Input/Output Formats

### XYZ Input Format

```
43
Coordinates from ORCA-job in Relaxed Surface Scan Step 1 E -67.189495490540
N -4.799640 -2.180299 5.415323
C -4.482000 -3.370000 6.245000
H -5.406000 -3.759000 6.676000
...
```

- **First line**: Number of atoms (integer)
- **Second line**: Comment/title (string)
- **Following lines**: Atom type and coordinates (element x y z)

### PDB Output Format

```
TITLE     XYZ to PDB conversion
REMARK   Generated from XYZ trajectory: structure.xyz
REMARK   Number of frames: 60
REMARK   Number of atoms: 43
MODEL        1
REMARK   Coordinates from ORCA-job in Relaxed Surface Scan Step 1 E -67.189495490540
ATOM      1  N   UNL A   1      -4.800  -2.180   5.415  1.00  0.00           N
ATOM      2  C   UNL A   1      -4.482  -3.370   6.245  1.00  0.00           C
ATOM      3  H   UNL A   1      -5.406  -3.759   6.676  1.00  0.00           H
...
ENDMDL
MODEL        2
...
END
```

## API Reference

### XYZToPDBConverter Class

#### Methods

- `__init__()`: Initialize the converter

- `read_xyz_trajectory(filename: str) -> List[Tuple[List[str], np.ndarray, str]]`:
  Read XYZ trajectory file and return list of frames.
  - **Parameters**: `filename` (str) - Path to XYZ trajectory file
  - **Returns**: List of tuples containing (atom_types, coordinates, comment) for each frame

- `write_pdb_frame(atom_types: List[str], coordinates: np.ndarray, frame_number: int, output_file, comment: str = "") -> None`:
  Write a single frame to PDB format.
  - **Parameters**:
    - `atom_types` (List[str]) - List of atom types
    - `coordinates` (np.ndarray) - Coordinates array (n_atoms x 3)
    - `frame_number` (int) - Frame number for MODEL record
    - `output_file` - File object to write to
    - `comment` (str) - Comment from XYZ file

- `convert_trajectory(xyz_filename: str, pdb_filename: str, title: str = "XYZ to PDB conversion") -> None`:
  Convert XYZ trajectory to PDB format.
  - **Parameters**:
    - `xyz_filename` (str) - Input XYZ trajectory filename
    - `pdb_filename` (str) - Output PDB filename
    - `title` (str) - Title for the PDB file

- `convert_single_xyz_to_pdb(xyz_filename: str, pdb_filename: str, title: str = "XYZ to PDB conversion") -> None`:
  Convert a single XYZ structure to PDB format.
  - **Parameters**:
    - `xyz_filename` (str) - Input XYZ filename
    - `pdb_filename` (str) - Output PDB filename
    - `title` (str) - Title for the PDB file

### Convenience Functions

- `convert_xyz_to_pdb(xyz_filename: str, pdb_filename: str, title: str = "XYZ to PDB conversion")`:
  Wrapper function for trajectory conversion.

## Example Output

### Sample PDB Structure (First Frame)

```
TITLE     Test conversion
REMARK   Generated from XYZ trajectory: structure.xyz
REMARK   Number of frames: 60
REMARK   Number of atoms: 43
MODEL        1
REMARK   Coordinates from ORCA-job in Relaxed Surface Scan Step 1 E -67.189495490540
ATOM      1  N   UNL A   1      -4.800  -2.180   5.415  1.00  0.00           N
ATOM      2  C   UNL A   1      -4.482  -3.370   6.245  1.00  0.00           C
ATOM      3  H   UNL A   1      -5.406  -3.759   6.676  1.00  0.00           H
ATOM      4  H   UNL A   1      -4.062  -4.129   5.573  1.00  0.00           H
ATOM      5  C   UNL A   1      -3.466  -3.176   7.382  1.00  0.00           C
ATOM      6  H   UNL A   1      -3.895  -2.625   8.224  1.00  0.00           H
ATOM      7  H   UNL A   1      -2.569  -2.657   7.022  1.00  0.00           H
ATOM      8  O   UNL A   1      -3.110  -4.431   7.903  1.00  0.00           O
ATOM      9  H   UNL A   1      -2.674  -4.947   7.179  1.00  0.00           H
ATOM     10  C   UNL A   1      -2.090  -5.694   4.664  1.00  0.00           C
ATOM     11  O   UNL A   1      -2.894  -4.927   4.101  1.00  0.00           O
ATOM     12  O   UNL A   1      -1.811  -5.681   5.886  1.00  0.00           O
ATOM     13  C   UNL A   1      -1.380  -6.764   3.798  1.00  0.00           C
ATOM     14  H   UNL A   1      -1.761  -7.743   4.113  1.00  0.00            H
ATOM     15  H   UNL A   1      -0.310  -6.734   4.019  1.00  0.00            H
ATOM     16  N   UNL A   1      -1.590  -6.621   2.364  1.00  0.00           N
ATOM     17  H   UNL A   1      -1.129  -5.771   2.051  1.00  0.00            H
ATOM     18  H   UNL A   1      -2.585  -6.473   2.209  1.00  0.00            H
ATOM     19  C   UNL A   1       0.098  -3.679   5.286  1.00  0.00            C
ATOM     20  O   UNL A   1       0.844  -4.467   4.919  1.00  0.00            O
ATOM     21  O   UNL A   1      -0.667  -2.860   5.526  1.00  0.00            O
ATOM     22  C   UNL A   1      -3.611  -1.759   4.652  1.00  0.00            C
ATOM     23  H   UNL A   1      -3.884  -0.987   3.937  1.00  0.00            H
ATOM     24  H   UNL A   1      -2.843  -1.376   5.317  1.00  0.00            H
ATOM     25  H   UNL A   1      -3.203  -2.621   4.124  1.00  0.00            H
ATOM     26  C   UNL A   1      -5.847  -2.575   4.455  1.00  0.00            C
ATOM     27  H   UNL A   1      -6.091  -1.737   3.806  1.00  0.00            H
ATOM     28  H   UNL A   1      -5.482  -3.402   3.848  1.00  0.00            H
ATOM     29  H   UNL A   1      -6.743  -2.892   4.984  1.00  0.00            H
ATOM     30  C   UNL A   1      -5.290  -1.066   6.243  1.00  0.00            C
ATOM     31  H   UNL A   1      -5.593  -0.240   5.602  1.00  0.00            H
ATOM     32  H   UNL A   1      -6.143  -1.392   6.835  1.00  0.00            H
ATOM     33  H   UNL A   1      -4.504  -0.724   6.911  1.00  0.00            H
ATOM     34  S   UNL A   1       1.220  -4.542   8.603  1.00  0.00            S
ATOM     35  O   UNL A   1       1.137  -3.540   7.512  1.00  0.00            O
ATOM     36  C   UNL A   1       0.714  -6.148   7.875  1.00  0.00            C
ATOM     37  H   UNL A   1       1.520  -6.487   7.232  1.00  0.00            H
ATOM     38  H   UNL A   1       0.557  -6.853   8.682  1.00  0.00            H
ATOM     39  H   UNL A   1      -0.190  -6.017   7.284  1.00  0.00            H
ATOM     40  C   UNL A   1      -0.290  -4.310   9.627  1.00  0.00            C
ATOM     41  H   UNL A   1      -1.178  -4.388   9.007  1.00  0.00            H
ATOM     42  H   UNL A   1      -0.286  -5.072  10.396  1.00  0.00            H
ATOM     43  H   UNL A   1      -0.230  -3.324  10.077  1.00  0.00            H
ENDMDL
```

## Error Handling

The converter includes robust error handling for:

- Malformed XYZ files (skips invalid lines)
- Missing atom count or comment lines
- Invalid coordinate values
- File I/O errors
- Empty or corrupted frames

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## License

This project is open source and available under the MIT License.

## Author

Created for computational chemistry workflows and molecular dynamics analysis.