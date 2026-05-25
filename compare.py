from modeller import *

env = Environ()
aln = Alignment(env)

for (pdb, chain) in [
	('1gd6', 'A'),
	('1jse', 'A'),
	('1jug', 'A'),
	('1qqy', 'A'),
	('1iiz', 'A'),
	('1jsf', 'A'),
	('2eql', 'A'),
	('3lzt', 'A')
	
]:
	m = Model(env, file=pdb, model_segment=('FIRST:'+chain, 'LAST:'+chain))
	aln.append_model(m, atom_files=pdb, align_codes=pdb+chain)

aln.malign()
aln.malign3d()

aln.compare_structures()
aln.id_table(matrix_file='family.mat')
env.dendrogram(matrix_file='family.mat', cluster_cut=-1.0)

