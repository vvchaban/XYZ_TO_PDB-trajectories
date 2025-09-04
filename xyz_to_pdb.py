import numpy as np
from typing import List, Tuple, Optional

class XYZToPDBConverter:
    """
    Converter for XYZ trajectory files to PDB format.
    XYZ format: 
    - First line: number of atoms
    - Second line: comment/title
    - Following lines: atom_type x y z
    """
    
    def __init__(self):
        pass

    def read_xyz_trajectory(self, filename: str) -> List[Tuple[List[str], np.ndarray, str]]:
        """
        Read XYZ trajectory file and return list of frames.
        
        Args:
            filename (str): Path to XYZ trajectory file
            
        Returns:
            List[Tuple[List[str], np.ndarray, str]]: List of (atom_types, coordinates, comment) for each frame
        """
        frames = []
        
        with open(filename, 'r') as f:
            while True:
                # Read first line: number of atoms
                line = f.readline()
                if not line:
                    break
                
                try:
                    n_atoms = int(line.strip())
                except ValueError:
                    continue
                
                # Read second line: comment/title
                comment_line = f.readline()
                if not comment_line:
                    break
                comment = comment_line.strip()
                
                # Read atom data (n_atoms lines)
                atom_types = []
                coordinates = []
                
                for i in range(n_atoms):
                    atom_line = f.readline()
                    if not atom_line:
                        break
                    
                    parts = atom_line.strip().split()
                    if len(parts) >= 4:
                        atom_type = parts[0]
                        try:
                            x, y, z = map(float, parts[1:4])
                            atom_types.append(atom_type)
                            coordinates.append([x, y, z])
                        except ValueError:
                            continue
                
                if len(atom_types) == n_atoms:
                    frames.append((atom_types, np.array(coordinates), comment))
        
        return frames

    def write_pdb_frame(self, atom_types: List[str], coordinates: np.ndarray, 
                       frame_number: int, output_file, comment: str = "") -> None:
        """
        Write a single frame to PDB format.
        
        Args:
            atom_types (List[str]): List of atom types
            coordinates (np.ndarray): Coordinates array (n_atoms x 3)
            frame_number (int): Frame number for MODEL record
            output_file: File object to write to
            comment (str): Comment from XYZ file
        """
        output_file.write(f"MODEL     {frame_number:4d}\n")
        if comment:
            output_file.write(f"REMARK   {comment}\n")
        
        for i, (atom_type, coord) in enumerate(zip(atom_types, coordinates)):
            # Format atom type for PDB (ensure it's properly capitalized)
            element = atom_type.capitalize()
            if len(element) == 1:
                element = f" {element}  "
            elif len(element) == 2:
                element = f" {element} "
            else:
                element = element[:4].ljust(4)
            
            # PDB ATOM record format
            atom_record = (
                f"ATOM  {i+1:5d} {element} UNL A{1:4d}    "
                f"{coord[0]:8.3f}{coord[1]:8.3f}{coord[2]:8.3f}"
                f"  1.00  0.00           {atom_type.upper():>2s}\n"
            )
            output_file.write(atom_record)
        
        output_file.write("ENDMDL\n")

    def convert_trajectory(self, xyz_filename: str, pdb_filename: str, 
                          title: str = "XYZ to PDB conversion") -> None:
        """
        Convert XYZ trajectory to PDB format.
        
        Args:
            xyz_filename (str): Input XYZ trajectory filename
            pdb_filename (str): Output PDB filename
            title (str): Title for the PDB file
        """
        print(f"Reading XYZ trajectory from {xyz_filename}...")
        frames = self.read_xyz_trajectory(xyz_filename)
        
        if not frames:
            raise ValueError("No frames found in XYZ file")
        
        print(f"Found {len(frames)} frames with {len(frames[0][0])} atoms each")
        
        with open(pdb_filename, 'w') as f:
            # Write PDB header
            f.write(f"TITLE     {title}\n")
            f.write(f"REMARK   Generated from XYZ trajectory: {xyz_filename}\n")
            f.write(f"REMARK   Number of frames: {len(frames)}\n")
            f.write(f"REMARK   Number of atoms: {len(frames[0][0])}\n")
            
            # Write each frame
            for frame_num, (atom_types, coordinates, comment) in enumerate(frames, 1):
                self.write_pdb_frame(atom_types, coordinates, frame_num, f, comment)
            
            f.write("END\n")
        
        print(f"Successfully converted to PDB format: {pdb_filename}")

    def convert_single_xyz_to_pdb(self, xyz_filename: str, pdb_filename: str,
                                 title: str = "XYZ to PDB conversion") -> None:
        """
        Convert a single XYZ structure (not trajectory) to PDB format.
        
        Args:
            xyz_filename (str): Input XYZ filename
            pdb_filename (str): Output PDB filename
            title (str): Title for the PDB file
        """
        frames = self.read_xyz_trajectory(xyz_filename)
        
        if not frames:
            raise ValueError("No structure found in XYZ file")
        
        if len(frames) > 1:
            print(f"Warning: Multiple frames found, using only the first frame")
        
        atom_types, coordinates, comment = frames[0]
        
        with open(pdb_filename, 'w') as f:
            # Write PDB header
            f.write(f"TITLE     {title}\n")
            f.write(f"REMARK   Generated from XYZ file: {xyz_filename}\n")
            f.write(f"REMARK   Number of atoms: {len(atom_types)}\n")
            if comment:
                f.write(f"REMARK   Original comment: {comment}\n")
            
            # Write structure
            for i, (atom_type, coord) in enumerate(zip(atom_types, coordinates)):
                # Format atom type for PDB
                element = atom_type.capitalize()
                if len(element) == 1:
                    element = f" {element}  "
                elif len(element) == 2:
                    element = f" {element} "
                else:
                    element = element[:4].ljust(4)
                
                # PDB ATOM record format
                atom_record = (
                    f"ATOM  {i+1:5d} {element} UNL A{1:4d}    "
                    f"{coord[0]:8.3f}{coord[1]:8.3f}{coord[2]:8.3f}"
                    f"  1.00  0.00           {atom_type.upper():>2s}\n"
                )
                f.write(atom_record)
            
            f.write("END\n")
        
        print(f"Successfully converted to PDB format: {pdb_filename}")

def convert_xyz_to_pdb(xyz_filename: str, pdb_filename: str, title: str = "XYZ to PDB conversion"):
    """
    Convenience function to convert XYZ to PDB.
    
    Args:
        xyz_filename (str): Input XYZ filename
        pdb_filename (str): Output PDB filename
        title (str): Title for the PDB file
    """
    converter = XYZToPDBConverter()
    converter.convert_trajectory(xyz_filename, pdb_filename, title)

# Example usage
if __name__ == "__main__":
    # Test XYZ to PDB converter
    print("\nXYZ to PDB conversion example:")
    try:
        convert_xyz_to_pdb("structure.xyz", "structure.pdb", "Test conversion")
    except FileNotFoundError:
        print("structure.xyz not found - create an XYZ file to test")
    except Exception as e:
        print(f"Error: {e}")

