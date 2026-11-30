import os

PATH_PPM_PDB = '/PATH_TO_SAVE/NAME_unrelaxed_rank1s_ppm/'
ppm_input_file = '/PATH_TO_SAVE/NAME_unrelaxed_rank1s_ppm/NAME_unrelaxed_rank1s_ppm.inp'

if __name__ == '__main__':
	with open(ppm_input_file, 'w+') as f:
		f.write('2'+'\n')
		for pdb in os.listdir(PATH_PPM_PDB):
			if 'pdb' in pdb:
				f.write('no\n')
				f.write(pdb+'\n')
				f.write('1\n')
				f.write('ERm\n')
				f.write('Planar\n')
				f.write('out\n')
				f.write('A\n') 
