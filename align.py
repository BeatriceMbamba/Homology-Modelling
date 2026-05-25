from modeller import *

env = Environ()
aln = Alignment(env)
mdl = Model(env, file='1gd6', model_segment=('FIRST:A','LAST:A'))

aln.append_model(mdl, align_codes='1gd6A', atom_files='1gd6.pdb')
aln.append(file='geneX.ali', align_codes='geneX')

aln.align2d(max_gap_length=50)

aln.write(file='geneX-1gd6A.ali', alignment_format='PIR')
aln.write(file='geneX-1gd6A.pap', alignment_format='PAP')


