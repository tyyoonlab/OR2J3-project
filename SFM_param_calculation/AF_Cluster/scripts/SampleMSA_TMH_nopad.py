import argparse
import pandas as pd
from Bio import SeqIO
import numpy as np
import sys, os
from utils import *
import json

if __name__=='__main__':

    p = argparse.ArgumentParser(description=
    """
    Uniformly sample MSAs. 
    Originally from ClusterMSA.py
    """)
    
    p.add_argument("keyword", action="store", help="Keyword to call all generated MSAs.")
    p.add_argument("-i", action='store', help='fasta/a3m file of original alignment.')
    p.add_argument("-o", action="store", help='name of output directory to write MSAs to.')
    p.add_argument('--path_dssp' , action="store", help='path of dssp .json file')
    p.add_argument("--gap_cutoff", action='store', type=float, default=0.25, help='Remove sequences with gaps representing more than this frac of seq.')
    p.add_argument("--size", action="store", default=16, type=int, help='Number of MSA entry sampled (Default 16)')
    p.add_argument("--n_controls", action="store", default=100, type=int, help='Number of control msas to generate (Default 100)')
    p.add_argument('--verbose', action='store_true', help='Print cluster info as they are generated.')

    args = p.parse_args()
    
    os.makedirs(args.o, exist_ok=True)
    IDs, seqs = load_fasta(args.i)
    
    seqs = [''.join([x for x in s if x.isupper() or x=='-']) for s in seqs] # remove lowercase letters in alignment
    
    df = pd.DataFrame({'SequenceName': IDs, 'sequence': seqs})
    
    query_ = df.iloc[:1]
    #101 occur multiple times (at least2) in colabfold_search based msa, so remove it all
    query_indices = [i for i, x in enumerate(IDs) if x == "101"]
    df = df.drop(index=query_indices)
    df = df.reset_index(drop=True)

    #truncate sequence with respect to only TMH1~7 with 50aa pad    

    with open(args.path_dssp, 'r') as dssp_f:
        dssp_dict = json.load(dssp_f)
    a3m_ptn = (args.i).split('/')[-1].split('.')[0]
    #print(a3m_ptn)
    dssp_info = dssp_dict[a3m_ptn]
    TMH1_start = dssp_info[0][0]
    TMH7_end = dssp_info[6][1]

    startpos = TMH1_start
    endpos = TMH7_end

    seq_truncated = [s[startpos:endpos] for s in df['sequence']]
    df['seq_truncated'] = seq_truncated
    
        
    L1 = len(df.seq_truncated.iloc[0])
    L = len(df.sequence.iloc[0])
    N = len(df)
    
    df['frac_gaps'] = [x.count('-')/L1 for x in df['seq_truncated']]

    former_len=len(df)
    df = df.loc[df.frac_gaps<args.gap_cutoff]
    
    for i in range(args.n_controls):
        tmp = df.sample(n=args.size)
        tmp = pd.concat([query_, tmp], axis=0)
        write_fasta(tmp.SequenceName.tolist(), tmp.sequence.tolist(), outfile=args.o+'/'+args.keyword+'_U'+str(args.size)+'-'+"%03d" % i +'.a3m') 
