const fs=require('fs');
const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,AlignmentType,BorderStyle,ShadingType,TabStopType,Footer,PageNumber,HeadingLevel,PageBreak}=require('docx');
const OUT='/home/user/fluffy-meme/TEE_submission/';
const FONT='Times New Roman';
const W=9360; // text width DXA (Letter, 1" margins)
function runs(t0){ const t=t0; const fx=s=>s.split('{S}').join('*');
  const out=[]; const re=/(\*[^*]+\*|\^[^^]+\^|_\{[^}]+\})/g; let i=0,m;
  while((m=re.exec(t))){ if(m.index>i) out.push(new TextRun({text:fx(t.slice(i,m.index))}));
    const s=m[0]; if(s[0]=='*') out.push(new TextRun({text:fx(s.slice(1,-1)),italics:true}));
    else if(s[0]=='^') out.push(new TextRun({text:s.slice(1,-1),superScript:true}));
    else out.push(new TextRun({text:s.slice(2,-1),subScript:true}));
    i=m.index+s.length;}
  if(i<t.length) out.push(new TextRun({text:fx(t.slice(i))})); return out;}
const P=(t,o={})=>new Paragraph({children:runs(t),spacing:{after:0,line:480},indent:o.noindent?undefined:{firstLine:432},alignment:o.align,...(o.p||{})});
const PN=(t,o={})=>P(t,{...o,noindent:true});
const H1=t=>new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun(t)]});
const H2=t=>new Paragraph({heading:HeadingLevel.HEADING_2,children:[new TextRun(t)]});
const EQ=(t,n)=>new Paragraph({children:[new TextRun({text:'\t'}),...runs(t),new TextRun({text:'\t('+n+')'})],
  tabStops:[{type:TabStopType.CENTER,position:W/2},{type:TabStopType.RIGHT,position:W}],spacing:{before:120,after:120,line:360}});
const CAP=t=>new Paragraph({children:runs(t),keepNext:true,spacing:{before:240,after:120,line:276}});
const bd={style:BorderStyle.SINGLE,size:4,color:'000000'}, nb={style:BorderStyle.NONE,size:0,color:'FFFFFF'};
function TBL(rows,widths){const tot=widths.reduce((a,b)=>a+b,0);
  return new Table({width:{size:tot,type:WidthType.DXA},columnWidths:widths,
   rows:rows.map((r,ri)=>new TableRow({tableHeader:ri==0,cantSplit:true,children:r.map((c,ci)=>new TableCell({width:{size:widths[ci],type:WidthType.DXA},
    borders:{top:ri<=1?bd:nb,bottom:(ri==0||ri==rows.length-1)?bd:nb,left:nb,right:nb},
    margins:{top:40,bottom:40,left:80,right:80},
    children:[new Paragraph({children:ri==0?[new TextRun({text:c,bold:true,size:20})]:runs(c).map(x=>x),spacing:{line:240},alignment:ci==0?AlignmentType.LEFT:AlignmentType.LEFT})]}))}))});}
const SPACER=()=>new Paragraph({children:[],spacing:{after:120}});
const styles={default:{document:{run:{font:FONT,size:24}}},
  paragraphStyles:[
   {id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:FONT,size:24,bold:true},paragraph:{spacing:{before:360,after:120},keepNext:true,outlineLevel:0}},
   {id:'Heading2',name:'Heading 2',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:FONT,size:24,bold:true,italics:true},paragraph:{spacing:{before:240,after:120},keepNext:true,outlineLevel:1}}]};
const page={size:{width:12240,height:15840},margin:{top:1440,bottom:1440,left:1440,right:1440}};
const footer={default:new Footer({children:[new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({children:[PageNumber.CURRENT]})]})]})};
const save=(name,children)=>Packer.toBuffer(new Document({styles,sections:[{properties:{page},footers:footer,children}]})).then(b=>fs.writeFileSync(OUT+name,b));

const TITLE='When Not to Retrain: Maintaining Task-Specific AI Assets after Uncontrolled Platform Upgrades';
const ABSTRACT='Firms that fine-tune vendor foundation models must decide, after each vendor upgrade, whether to keep a stale adapter, buy a cheaper partial transfer, or retrain. We model this maintenance decision as optimal stopping under an upgrade process the firm does not control. The optimal policy is a value threshold above static break-even, and a closed-form reservation price bounds what a transfer method is worth. Faster release cadence and better portability both delay retraining, and transfer is optimal only for mid-value assets. Measurements on open language-model pairs show that, at measured costs, transfer rarely pays.';
const KEYWORDS='Real options; replacement and maintenance; capital investment analysis; economic decision analysis; foundation models';

// ---------------- Manuscript body ----------------
let TABLES=[], CUR=null;
const realTBL=TBL;
function buildBody(){
TABLES=[]; CUR=null;
const CAP=t=>{CUR={cap:t,note:null}; TABLES.push(CUR); return new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:120,after:120},children:[new TextRun({text:'['+t.split('.')[0]+' near here]',italics:true})]});};
const TBL=(rows,w)=>{CUR.tbl=[rows,w]; return null;};
const SPACER=()=>null;
const M=[];
M.push(H1('1. Introduction'));
[
'Firms increasingly treat a fine-tuned adapter on a third-party foundation model as a task-specific asset (Hu et al., 2021). That asset sits on a platform the firm does not govern. Vendors release new base models on their own cadence; each release changes the hidden activations the adapter was trained against, so performance falls until the firm copies the old weights, transfers them, or retrains (Sculley et al., 2015; Tiwana et al., 2010). The recurring question is not whether to adopt the platform. It is when, and at what price, to repair an installed complement after an upgrade the owner did not choose.',
'Information systems research has a mature language for the first of those decisions. Real options have been used to value flexibility in IT investment and platform adoption under uncertainty and irreversibility (Benaroch, 2002; Benaroch et al., 2006, 2007; Fichman, 2004). We use the same mathematics, but for a different managerial object. Adoption options price the right to start. Maintenance options price the right to defer a costly reset of an asset that is already in production while the platform underneath it moves. That shift matters because the comparative statics reverse a common intuition: holding upgrade size and retraining cost fixed, a faster vendor release rate makes a stale adapter less, not more, urgent to retrain, because the next reset arrives sooner anyway.',
'Three questions follow. When should the firm retrain after an upgrade? How much should it pay for a cheaper transfer that recovers only part of the loss? And how much do inexpensive transfer methods actually recover on real model pairs? We answer them with a stopping threshold *v*{S}(*R*), expected policy costs *W*_{j}(*v*), and a reservation price Γ(*R*_{A}, *R*_{C}) for transfer. The pricing engine is standard. The decision object—copy, partial transfer, or retrain of a complementor asset—and the price ceiling on transfer tools are not.',
'To feed the rule with numbers a firm can measure, we specify Anchored Calibration Transfer (ACT). ACT keeps the LoRA up-projection fixed and refits the down-projection from unlabeled task prompts, with per-layer ridge strength chosen on held-out prompts. ACT is a measurement device for recovery *R*_{A} and cost *C*_{A}, not the theoretical contribution. On a controlled toy network it beats copying at every nonzero drift. On five open language-model pairs that share a tokenizer, the same gap appears only under large drift, and compute cost is 0.32–0.60 of a retrain. Plugging the measured inputs into the rule makes ACT optimal for one pair and “copy now, retrain later” optimal for the other four.',
'The paper speaks to managers who already run adapters in production and to research on platform dependence and IT maintenance (Ramasubbu and Kemerer, 2016; Swanson, 1976; Tiwana et al., 2010). The usable output is narrow: three inputs per upgrade and a policy that says when not to retrain.'
].forEach(t=>M.push(P(t)));

M.push(H1('2. Related work'));
M.push(H2('2.1 Adapter maintenance across model upgrades'));
M.push(P('LoRA adapters are tied to the base weights they were trained on (Hu et al., 2021). LoRASuite transfers existing LoRA weights with transfer matrices and layer alignment (Li et al., 2025). Trans-LoRA uses synthetic data rather than the original labeled set, motivated by cloud-model deprecation (Wang et al., 2024). Both papers propose algorithms. We do not compete with them on transfer quality. We ask when a transfer of a given quality and price beats copying or retraining.'));
M.push(H2('2.2 Maintenance of machine learning systems'));
M.push(P('Sculley et al. (2015) argue that production machine learning systems carry hidden technical debt, including costs forced by changes in dependencies. We price one such cost—the retraining forced by a platform upgrade—and show when a partial repair is worth buying.'));
M.push(H2('2.3 Real options in information systems'));
M.push(P('Irreversible investment under uncertainty is classically a stopping problem: the firm waits past static break-even because value may still rise (Dixit and Pindyck, 1994; McDonald and Siegel, 1986). Information systems research used that structure to value adoption, staging, and nested IT investments (Benaroch, 2002; Benaroch et al., 2006, 2007; Fichman, 2004). Those papers ask whether and when to start. We ask how to keep an installed AI complement alive when the platform vendor moves. The option is the right to defer retraining; the alternatives are copy and transfer. Using option pricing as the engine does not make the maintenance problem a restatement of the adoption problem. The hypotheses we take to data are about release cadence, portability, and mid-value use of transfer tools—not about the existence of option value, which is already established.'));
M.push(H2('2.4 IT maintenance and platform dependence'));
M.push(P('Software maintenance is a distinct cost of managing IT assets (Swanson, 1976). Technical debt and client–vendor maintenance interact over long system lives (Ramasubbu and Kemerer, 2016). Platforms and ecosystems coevolve in architecture, governance, and environment (Tiwana et al., 2010). An adapter owner is a complementor on a platform whose evolution it does not control. Each vendor release forces adaptive maintenance. Table 1 maps model quantities onto these constructs.'));
M.push(CAP('Table 1. Mapping of model quantities to managerial and information systems constructs.'));
M.push(TBL([['Model quantity','Managerial interpretation','Related construct'],
 ['μ','Vendor release rate for new base models','Platform evolution (Tiwana et al., 2010)'],
 ['1 − *R*','Value lost when the asset is copied unchanged','Coupling of complement and platform'],
 ['*C*_{N}','Full restore cost, including labor and revalidation','IT maintenance; technical debt'],
 ['*v*, σ','Business value of the adapter and its uncertainty','Option value of IT assets'],
 ['*C*_{A}, *R*_{A}','Price and recovery of a partial repair','Adaptive maintenance (Swanson, 1976)']],[1600,3880,3880]));
M.push(SPACER());

M.push(H1('3. Problem setup'));
M.push(P('An adapter runs on a base model upgraded at Poisson rate μ per year. At an upgrade the firm chooses one of three policies. Losses accrue until the next upgrade.'));
M.push(P('*Copy.* Load the old adapter into the new model unchanged. Cost 0, recovery *R*_{C}.'));
M.push(P('*Transfer* (ACT in the measurements). Apply a data-light correction. Cost *C*_{A}, recovery *R*_{A}.'));
M.push(P('*Retrain.* Train a fresh adapter on the new model. Cost *C*_{N}, recovery 1.'));
M.push(P('Recovery for method *m* is'));
M.push(EQ('*R* = (*L*_{none} − *L*_{m}) / (*L*_{none} − *L*_{retrain}),',1));
M.push(PN('where *L* is held-out loss and “none” is the upgraded model with no adapter. *R* = 0 means the adapter adds nothing; *R* = 1 matches a full retrain. A stale adapter therefore loses a fraction 1 − *R* of the value it would have delivered.'));
M.push(P('Annual value *v* follows a geometric Brownian motion with growth *g* and volatility σ. Cash flows are discounted at ρ. Costs are expressed in units of the retraining cost, so *C*_{N} = 1. Assumption A: ρ + μ > *g*, so the discounted value of a stale adapter over one upgrade epoch is finite. The firm may keep the stale adapter and retrain later, at any time before the next upgrade. Choosing that time is the option we price.'));

M.push(H1('4. The maintenance model'));
M.push(P('This section records the closed forms needed for the decision rule. Proofs follow value matching and smooth pasting for geometric Brownian motion and are in Appendix C. The economics are standard; the objects we take from them—the retraining threshold as a function of recovery, the mid-value transfer region, and the reservation price of a transfer tool—are the managerial content.'));
M.push(H2('4.1 Loss coefficient, option value, and threshold'));
M.push(P('With no retraining, a stale adapter at value *v* loses (1 − *R*)*v* per year until the next upgrade. Discounting at ρ, growth *g* and hazard μ gives a loss proportional to *v*, with coefficient'));
M.push(EQ('*k*(*R*) = (1 − *R*) / (ρ + μ − *g*).',2));
M.push(PN('Let β > 1 be the positive root of'));
M.push(EQ('*Q*(β) = (1/2)σ^2^β(β − 1) + *g*β − (ρ + μ) = 0.',3));
M.push(P('*Proposition 1.* Under Assumption A the option to retrain at cost *C*_{N}, operating at recovery *R*, is worth'));
M.push(EQ('*F*(*v*) = (*kv*{S} − *C*_{N})(*v*/*v*{S})^β^ for *v* < *v*{S};   *F*(*v*) = *kv* − *C*_{N} for *v* ≥ *v*{S}.',4));
M.push(PN('The expected cost of a policy that keeps the option and charges no transfer fee is *k*(*R*)*v* − *F*(*v*).'));
M.push(P('*Proposition 2.* Retraining is optimal when value reaches'));
M.push(EQ('*v*{S}(*R*) = [β/(β − 1)] *C*_{N} / *k*(*R*).',5));
M.push(PN('The factor β/(β − 1) > 1 is the markup over static break-even. The firm waits beyond break-even because value may still rise.'));
M.push(P('*Proposition 3.* *v*{S} rises with recovery *R*, because a better copy or transfer loses less per year. It also rises with upgrade frequency μ, because a stale adapter is replaced sooner anyway, and with volatility σ, because waiting is worth more. Better portability, more frequent upgrades, and higher uncertainty all delay retraining.'));
M.push(H2('4.2 Policy costs and the transfer region'));
M.push(P('*Proposition 4.* A policy *j* with recovery *R*_{j} and transfer cost *C*_{j} that keeps the retraining option has expected cost'));
M.push(EQ('*W*_{j}(*v*) = *C*_{j} + *k*_{j}*v* − *F*_{j}(*v*) for *v* < *v*_{j}{S};   *W*_{j}(*v*) = *C*_{j} + *C*_{N} for *v* ≥ *v*_{j}{S}.',6));
M.push(PN('Retraining now costs *C*_{N}. Transfer is optimal on the set where *W*_{A}(*v*) < min{*W*_{C}(*v*), *C*_{N}}. In every parameterization we computed, that set was a single interval [*v*_{lo}, *v*_{hi}).'));
M.push(H2('4.3 Reservation price of a transfer tool'));
M.push(P('The largest transfer cost worth paying for a method with recovery *R*_{A}, given copy at *R*_{C}, is'));
M.push(EQ('Γ(*R*_{A}, *R*_{C}) = sup_{v} [min{*W*_{C}(*v*), *C*_{N}} − (*k*_{A}*v* − *F*_{A}(*v*))].',7));
M.push(PN('Transfer is used for some *v* if and only if *C*_{A} < Γ. Γ is not an option price. It is the reservation price of an IT-service purchase: the most the firm should pay a vendor or an internal team for a transfer tool, given how much value copying already saves. Managers can compute it once *R*_{C}, *R*_{A}, and the economic primitives are known.'));

M.push(H1('5. Measuring the three inputs: ACT'));
M.push(P('The rule needs *R*_{C}, *R*_{A}, and *C*_{A}/*C*_{N}. Copy recovery is cheap to measure: load the old adapter and evaluate. Transfer recovery and cost depend on the method. We use ACT so that those two numbers are generated by a specified, reproducible procedure rather than by an unnamed cheap fix. Algorithmic details and the controlled-drift design are in Appendices A and B.'));
M.push(H2('5.1 Method'));
M.push(P('For one LoRA module, let *X*_{s} be module inputs on calibration prompts under the source model and *X*_{t} the inputs under the target model. ACT keeps the up-projection *B* fixed and solves a ridge-regularized least-squares problem (Hoerl and Kennard, 1970) for the new down-projection:'));
M.push(EQ('*A*_{t} = *A*_{s}(*X*_{s}*X*_{t}^T^ + λ*I*)(*X*_{t}*X*_{t}^T^ + λ*I*)^−1^,   λ = α tr(*X*_{t}*X*_{t}^T^)/*d*,',8));
M.push(PN('with *d* the module input width. As α → ∞, ACT reduces to copy; as α → 0 it fits the calibration data exactly. α is chosen per layer from 13 log-spaced values in [10^−3^, 10^3^] on an 80/20 split of unlabeled prompts. Layers are corrected from the input side so upstream errors are not carried forward. Cost is forward passes of both models plus a handful of *d* × *d* linear solves, measured as wall-clock time relative to retraining.'));
M.push(H2('5.2 Controlled drift'));
M.push(P('A 4-layer tanh multilayer perceptron of width 32 with rank-4 LoRA on every layer is upgraded by rotating each hidden basis by angle *s* and adding noise of scale 0.3*s*/√*d*. Table 2 reports recovery on 2,000 test inputs, five seeds. ACT beats copy at every nonzero drift; the gap grows with *s*. Matching the adapter’s change, not the full layer output, is what works. Calibration with 32 unlabeled prompts is already enough at moderate drift. Across 75 layers, log α correlates negatively with measured activation drift (Spearman −0.30, *p* = 0.01): layers that moved more receive a weaker anchor.'));
M.push(CAP('Table 2. Recovery *R* in the toy simulation by drift (mean ± s.d., 5 seeds).'));
M.push(TBL([['Drift s','Copy RC','ACT RA','Per-layer independent','Full-output matching'],
['0.0','1.000 ± 0.000','1.000 ± 0.000','1.000 ± 0.000','1.000 ± 0.000'],
['0.1','0.996 ± 0.000','0.998 ± 0.000','0.998 ± 0.000','0.972 ± 0.002'],
['0.2','0.982 ± 0.002','0.990 ± 0.001','0.990 ± 0.001','0.858 ± 0.006'],
['0.3','0.955 ± 0.004','0.975 ± 0.002','0.975 ± 0.002','0.576 ± 0.023'],
['0.5','0.846 ± 0.011','0.910 ± 0.009','0.909 ± 0.008','−0.323 ± 0.058'],
['0.8','0.489 ± 0.037','0.692 ± 0.037','0.689 ± 0.035','−2.604 ± 0.239']],[1200,1860,1860,2220,2220]));
M.push(SPACER());

M.push(H1('6. Numerical analysis'));
M.push(P('We set ρ = 0.10, μ = 2, *g* = 0.20, σ = 0.40 and *C*_{N} = 1. These give β = 4.43 and markup β/(β − 1) = 1.29. Recovery rates are seed means from Section 7. *C*_{A} is the median of the pairs’ mean measured cost ratios, 0.359 *C*_{N}. Economic primitives are illustrative and should be replaced with firm-specific values.'));
M.push(CAP('Table 3. Optimal policy and reservation price Γ (*C*_{A} = 0.359 *C*_{N}).'));
M.push(TBL([['Pair','RC','RA','v*C','v*A','Optimal policy','Γ'],
['Pythia +10k','0.946','0.946','45.55','45.16','Copy; retrain at v ≥ 45.55','0.00'],
['Pythia +30k','0.925','0.938','32.79','39.36','Copy; retrain at v ≥ 32.79','0.12'],
['Pythia +70k','0.459','0.739','4.54','9.40','Copy < 2.60; ACT mid; retrain ≥ 4.77','0.43'],
['SmolLM2 instr.','0.740','0.741','9.45','9.49','Copy; retrain at v ≥ 9.45','0.00'],
['Qwen2.5 instr.','0.683','0.715','7.74','8.62','Copy; retrain at v ≥ 7.74','0.07']],[1600,780,780,900,900,3600,800]));
M.push(SPACER());
M.push(P('Only Pythia +70k has Γ above the measured *C*_{A}, so transfer is optimal only there, and only for adapters worth 2.60 to 4.77 times the retraining cost. Where ACT does not improve on copy, Γ is zero: there is nothing to buy. On the remaining pairs ACT would have to cost about 0.12 *C*_{N} or 0.07 *C*_{N}—three to five times cheaper than measured—to be worth using.'));
M.push(P('More frequent upgrades push both thresholds up (Table 4). Higher volatility also delays retraining. A 200,000-path Monte Carlo of the copy policy matches the closed form of Proposition 1 within sampling error except near the threshold, where a daily step overshoots; a four-times-finer step closes the gap (Table 5).'));
M.push(CAP('Table 4. Retraining thresholds for Pythia +70k by upgrade frequency.'));
M.push(TBL([['μ per year','Interval (months)','v*C','v*A'],['0.5','24','1.42','2.94'],['1','12','2.48','5.14'],['2','6','4.54','9.40'],['4','3','8.54','17.68']],[2340,2340,2340,2340]));
M.push(CAP('Table 5. Monte Carlo check of closed-form cost, copy policy, Pythia +70k.'));
M.push(TBL([['Initial v','Simulated cost','Closed form'],['0.5','0.1422 ± 0.0004','0.1423'],['2.0','0.5626 ± 0.0013','0.5615'],['4.0','0.9759 ± 0.0014','0.9717']],[3120,3120,3120]));
M.push(SPACER());
M.push(P('If recovery were at the toy levels and *C*_{A} were only 0.05 *C*_{N}, transfer would be optimal over a wide mid-value band at every drift and Γ would be 0.31–0.38 (Table 6). That counterfactual isolates the binding constraint in the real-model study: cost, not the absence of a recovery gain.'));
M.push(CAP('Table 6. Policy regions with toy recoveries and *C*_{A} = 0.05 *C*_{N}.'));
M.push(TBL([['Drift','RC','RA','Copy until','ACT until','Retrain from','Γ'],
['0.1','0.996','0.998','46.41','868.42','868.42','0.377'],
['0.2','0.982','0.990','11.32','206.15','206.15','0.371'],
['0.3','0.955','0.975','4.78','82.18','82.18','0.357'],
['0.5','0.846','0.910','1.48','22.98','22.98','0.333'],
['0.8','0.489','0.692','0.47','6.68','6.68','0.312']],[1000,1100,1100,1540,1540,1540,1540]));
M.push(SPACER());

M.push(H1('7. Evidence on real model pairs'));
M.push(P('We measure *R*_{C}, *R*_{A}, and *C*_{A}/*C*_{N} on five open pairs that share a tokenizer—three Pythia checkpoint pairs (Biderman et al., 2023), SmolLM2 base to instruct (Ben Allal et al., 2025), and Qwen2.5 base to instruct (Qwen Team, 2024)—using GSM8K question–answer text (Cobbe et al., 2021). Protocol: train LoRA on the source; retrain on the target (defines *C*_{N}); copy; apply ACT with 128 unlabeled prompts; evaluate held-out response negative log-likelihood. Adapters have rank 8, LoRA α = 16, and cover every linear layer in the decoder blocks. Three seeds change the data subset, training order, and initialization. Models have 160M–500M parameters and were run on CPU. Full protocol is Appendix A. Code is in the accompanying repository.'));
M.push(CAP('Table 7. Measured recovery and cost (mean ± s.d., 3 seeds).'));
M.push(TBL([['Pair','RC','RA','RA − RC','Seeds ACT > copy','CA / CN'],
['Pythia +10k','0.946 ± 0.018','0.946 ± 0.019','−0.000 ± 0.003','2 of 3','0.324 ± 0.005'],
['Pythia +30k','0.925 ± 0.038','0.938 ± 0.033','+0.013 ± 0.004','3 of 3','0.359 ± 0.008'],
['Pythia +70k','0.459 ± 0.053','0.739 ± 0.038','+0.280 ± 0.028','3 of 3','0.347 ± 0.021'],
['SmolLM2 instr.','0.740 ± 0.051','0.741 ± 0.044','+0.001 ± 0.007','1 of 3','0.604 ± 0.046'],
['Qwen2.5 instr.','0.683 ± 0.020','0.715 ± 0.011','+0.033 ± 0.014','3 of 3','0.531 ± 0.047']],[1640,1540,1540,1640,1360,1640]));
M.push(SPACER());
M.push(P('Drift decides the gain. Across the Pythia series, extra pretraining steps raise drift and the ACT–copy gap moves from zero to +0.28. At +70k, copying recovers 0.459 of the retraining gain and ACT recovers 0.739, winning on all three seeds. Base-to-instruct upgrades are a different kind of shift: copying already recovers 0.68–0.74, and a linear re-alignment of the down-projection adds little, especially on SmolLM2. We do not claim a general theory of why instruction tuning resists this correction.'));
M.push(P('ACT is far costlier than a 0.05 *C*_{N} thought experiment. Seed-mean *C*_{A}/*C*_{N} ranges from 0.32 to 0.60 (median 0.359). Differences of a few thousandths in recovery are not meaningful given seed standard deviations of 0.01–0.05. Recovery is negative log-likelihood only, not generated-answer accuracy. Adding data-preparation and revalidation labor to *C*_{N} would lower the measured ratio and widen the ACT region. Results may not carry to billion-parameter models or GPU training regimes.'));

M.push(P('*Labor in the retraining cost.* Measured *C*_{A}/*C*_{N} counts compute only. Let *m* be the ratio of the full retraining cost—including labeled-data preparation and revalidation labor—to retraining compute. Because ACT needs no labeled data, its cost stays at compute, so *C*_{A}/*C*_{N} falls to the measured ratio divided by *m*. Table 8 uses each pair’s own measured ratio. The transfer region widens with *m*: for Pythia +70k it grows from [2.49, 4.87) at *m* = 1 to [0.24, 8.16) at *m* = 10; Pythia +30k enters the transfer region at *m* = 3 and Qwen2.5 at *m* = 10. Pythia +10k and SmolLM2 never do, because Γ is essentially zero: when transfer recovers nothing beyond copying, no price makes it worth buying. If ACT also bears a quarter of the non-compute labor (revalidation), only Pythia +70k keeps a transfer region, [1.79, 5.60) at *m* = 10. The qualitative conclusion—transfer pays only where drift is large and copy recovery is low—is robust to the labor assumption.'));
M.push(CAP('Table 8. Transfer region (adapter value *v* in units of *C*_{N}) when full retraining cost is *m* times retraining compute; ACT cost is compute only.'));
M.push(TBL([['Pair','Γ','m = 1','m = 2','m = 3','m = 5','m = 10'],
['Pythia +10k','0.000','—','—','—','—','—'],
['Pythia +30k','0.123','—','—','[20.66, 25.40)','[10.66, 31.76)','[5.25, 34.26)'],
['Pythia +70k','0.432','[2.49, 4.87)','[1.18, 6.40)','[0.79, 7.02)','[0.47, 7.60)','[0.24, 8.16)'],
['SmolLM2 instr.','0.002','—','—','—','—','—'],
['Qwen2.5 instr.','0.069','—','—','—','—','[3.30, 6.79)']],[1560,760,1340,1340,1460,1460,1440]));
CUR.note='Note: — means the transfer region is empty; the policy is to copy and retrain at *v*{S}_{C}.';
M.push(SPACER());
M.push(H1('8. Discussion'));
M.push(H2('8.1 A practical rule'));
M.push(P('Estimate three numbers per upgrade: copy recovery *R*_{C}, transfer recovery *R*_{A}, and the cost ratio *C*_{A}/*C*_{N}. If *C*_{A} < Γ(*R*_{A}, *R*_{C}), keep mid-value adapters on transfer, copy low-value ones, and retrain those that have crossed the transfer band. If *C*_{A} ≥ Γ, ignore the transfer tool. Test the copy first. In the two smaller-drift Pythia pairs the copy already recovered 0.93–0.95, so transfer had almost nothing to sell. Express adapter value in multiples of retraining cost: with our illustrative primitives the copy threshold ranges from 4.5 to 45 times *C*_{N}. Count the full retraining cost. Labor in *C*_{N} lowers *C*_{A}/*C*_{N} and can move a pair into the transfer region.'));
M.push(H2('8.2 Implications for research'));
M.push(P('The paper extends the options lens from adoption of IT assets to maintenance of complements under platform dependence. The vendor’s upgrade rate μ is exogenous risk. Propositions 3 and 4 yield three hypotheses.'));
M.push(P('*H1 (release cadence).* Holding asset value, upgrade size, and retraining cost fixed, a faster vendor release rate leads to fewer upgrades that trigger retraining.'));
M.push(P('*H2 (portability).* The more value an asset keeps when copied (higher *R*_{C}), the higher the value at which its owner retrains.'));
M.push(P('*H3 (mid-value assets).* Use of adaptive transfer concentrates on assets of intermediate value: low-value assets are copied and high-value assets are retrained.'));
M.push(P('H1 is ceteris paribus and counterintuitive, and observational platform data are a poor test of it unless upgrade size is measured; Appendix D reports an exploratory check of public adapter metadata that illustrates this difficulty.'));
M.push(H2('8.3 Limitations'));
M.push(P('Economic primitives are illustrative. Recovery is negative log-likelihood on 160M–500M models with three seeds and 500 training examples. *C*_{A}/*C*_{N} counts compute time only, although Table 8 shows the conclusions are robust to adding labor. The model assumes fixed recovery per method, an immediate retraining effect, and independent Poisson upgrades. Real upgrades vary in size, and a firm may learn *R* only after transferring. ACT needs activations of both models and a shared tokenizer, which excludes vocabulary or architecture changes. The claim that the ACT region is a single interval is numerical, not proved.'));

M.push(H1('9. Conclusion'));
M.push(P('After a vendor upgrade, the question for an adapter owner is often when not to retrain. The answer is a threshold above static break-even and a reservation price for any cheaper repair. Transfer is worth buying only when it recovers enough, costs little enough, and the asset sits in a mid-value band. On the open-model pairs we measured, that conjunction holds once. Elsewhere the prescribed policy is to copy and wait. Whether a cheaper or stronger transfer changes that verdict is an empirical question the same three inputs can answer as methods improve.'));

M.push('__DECL__');
M.push(H1('References'));
const REFS=[
'Ben Allal, L., Lozhkov, A., Bakouch, E., et al. (2025) SmolLM2: when smol goes big—data-centric training of a small language model. arXiv preprint arXiv:2502.02737.',
'Benaroch, M. (2002) Managing information technology investment risk: a real options perspective. *Journal of Management Information Systems*, 19(2), 43–84.',
'Benaroch, M., Jeffery, M., Kauffman, R.J. and Shah, S. (2007) Option-based risk management: a field study of sequential information technology investment decisions. *Journal of Management Information Systems*, 24(2), 103–140.',
'Benaroch, M., Shah, S. and Jeffery, M. (2006) On the valuation of multistage information technology investments embedding nested real options. *Journal of Management Information Systems*, 23(1), 239–261.',
'Biderman, S., Schoelkopf, H., Anthony, Q., et al. (2023) Pythia: a suite for analyzing large language models across training and scaling. arXiv preprint arXiv:2304.01373.',
'Cobbe, K., Kosaraju, V., Bavarian, M., et al. (2021) Training verifiers to solve math word problems. arXiv preprint arXiv:2110.14168.',
'Dixit, A.K. and Pindyck, R.S. (1994) *Investment under Uncertainty*. Princeton University Press, Princeton, NJ.',
'Fichman, R.G. (2004) Real options and IT platform adoption: implications for theory and practice. *Information Systems Research*, 15(2), 132–154.',
'Hoerl, A.E. and Kennard, R.W. (1970) Ridge regression: biased estimation for nonorthogonal problems. *Technometrics*, 12(1), 55–67.',
'Hu, E.J., Shen, Y., Wallis, P., et al. (2021) LoRA: low-rank adaptation of large language models. arXiv preprint arXiv:2106.09685.',
'Li, Y., Meng, F., Zhang, M., Zhu, S., Wang, S. and Xu, M. (2025) LoRASuite: efficient LoRA adaptation across large language model upgrades. arXiv preprint arXiv:2505.13515.',
'McDonald, R. and Siegel, D. (1986) The value of waiting to invest. *Quarterly Journal of Economics*, 101(4), 707–727.',
'Qwen Team (2024) Qwen2.5 technical report. arXiv preprint arXiv:2412.15115.',
'Ramasubbu, N. and Kemerer, C.F. (2016) Technical debt and the reliability of enterprise software systems: a competing risks analysis. *Management Science*, 62(5), 1487–1510.',
'Sculley, D., Holt, G., Golovin, D., et al. (2015) Hidden technical debt in machine learning systems, in *Advances in Neural Information Processing Systems 28*, Curran Associates, Red Hook, NY, pp. 2503–2511.',
'Swanson, E.B. (1976) The dimensions of maintenance, in *Proceedings of the 2nd International Conference on Software Engineering*, IEEE Computer Society Press, Los Alamitos, CA, pp. 492–497.',
'Tiwana, A., Konsynski, B. and Bush, A.A. (2010) Research commentary—platform evolution: coevolution of platform architecture, governance, and environmental dynamics. *Information Systems Research*, 21(4), 675–687.',
'Wang, R., Ghosh, S., Cox, D., et al. (2024) Trans-LoRA: towards data-free transferable parameter efficient finetuning. arXiv preprint arXiv:2405.17258.'];
REFS.forEach(r=>M.push(new Paragraph({children:runs(r),indent:{left:432,hanging:432},spacing:{after:0,line:480}})));

M.push(new Paragraph({children:[new PageBreak()]}));
M.push(H1('Appendix A. Measurement protocol on real model pairs'));
M.push(P('This appendix records the protocol summarized in Section 7 so that *R*_{C}, *R*_{A}, and *C*_{A}/*C*_{N} can be reproduced. The design is fixed across pairs. Interrupted runs resume from saved pair-level artifacts.'));
M.push(H2('A.1 Task, data, and splits'));
M.push(P('All pairs use GSM8K question–answer text (Cobbe et al., 2021). Training uses 500 examples, evaluation 200 examples, and ACT calibration 128 unlabeled prompts. Sequences are truncated at 256 tokens. Seeds 0, 1, and 2 resample the data subset and reshuffle training order. Seed 0 is the original unseeded initialization; seeds 1 and 2 also reseed adapter initialization.'));
M.push(H2('A.2 Models and adapters'));
M.push(P('Pairs share a tokenizer and require no access approval: Pythia-160M at training steps 133k→143k (+10k), 113k→143k (+30k), and 73k→143k (+70k); SmolLM2-360M base→instruct; Qwen2.5-0.5B base→instruct. LoRA rank is 8 and LoRA alpha is 16 on every linear layer in the decoder blocks. Training runs 300 steps, batch size 4, learning rate 5 × 10^−4^.'));
M.push(H2('A.3 Conditions and timing'));
M.push(P('Five conditions are evaluated on held-out response negative log-likelihood: none (upgraded model, no adapter), copy, ACT, retrain, and the source-model adapter as a reference during development. Wall-clock time of ACT versus retrain defines *C*_{A}/*C*_{N}. Across 15 runs ACT took 2.0–14.7 minutes and retraining 6.1–26.7 minutes on CPU. Recovery is computed as in Equation (1).'));
M.push(H2('A.4 What this protocol does not measure'));
M.push(P('It does not score generated answers, human utility, or safety. It does not include labeled-data acquisition or revalidation labor in *C*_{N}. It does not cover vocabulary-changing or architectural upgrades. Those omissions bias *C*_{A}/*C*_{N} upward and the ACT region downward, which is conservative for the claim that transfer is rarely optimal at the measured cost.'));
M.push(H1('Appendix B. Toy simulation design'));
M.push(P('The source network is a 4-layer tanh multilayer perceptron of width 32. Rank-4 LoRA is attached to every layer. An upgrade rotates each hidden basis by angle *s* (drift) and adds Gaussian noise of scale 0.3*s*/√*d*. Input and output bases are fixed, as with a shared tokenizer. Adapters are trained on 2,000 labeled examples. ACT uses 256 unlabeled inputs unless the calibration-size sweep says otherwise. Recovery is measured on 2,000 held-out inputs and averaged over five seeds.'));
M.push(P('Ablations reported in Table 2: (i) per-layer independent correction, which does not feed corrected upstream activations into later layers; (ii) full-output matching, which fits the entire layer output rather than the adapter-induced change. Full-output matching collapses as drift grows and falls below zero recovery. A calibration-size sweep at *s* = 0.3 finds that ACT beats copy on 4 of 5 seeds with 8 or 16 prompts and on 5 of 5 seeds with 32 or more; *R*_{A} rises from 0.956 at *n* = 8 to 0.977 at *n* = 1,024. A fixed α = 10^5^ reproduces copy (*R*_{A} = 0.955); α in [10^−3^, 10^−1^] yields 0.975–0.976.'));
M.push(H1('Appendix C. Proof sketches'));
M.push(P('The environment is standard: *v* follows d*V* = *gV* d*t* + σ*V* d*Z*, killed at the first event of a Poisson process with intensity μ, discounted at ρ, with Assumption A. A stale adapter leaks (1 − *R*)*v* per year. Integrating the expected discounted leak until the next upgrade produces Equation (2).'));
M.push(P('The firm can stop and pay *C*_{N} to restore *R* = 1. Let *F*(*v*) be the value of that option. In the continuation region the generator of *v*, net of the Poisson reset of the option, yields'));
M.push(EQ('(1/2)σ^2^*v*^2^*F*″ + *gvF*′ − (ρ + μ)*F* + μ · 0 = 0',9));
M.push(PN('if a new upgrade arrives before exercise and forces a new decision (the continuation value after an upgrade is absorbed into the policy-cost recursion of Section 4; the single-epoch problem prices the wait until either exercise or the next upgrade). The homogeneous solution that stays finite at *v* = 0 is *Av*^β^, where β > 1 solves Equation (3).'));
M.push(P('Value matching and smooth pasting at *v*{S} give'));
M.push(EQ('*A*(*v*{S})^β^ = *kv*{S} − *C*_{N},   β*A*(*v*{S})^β−1^ = *k*.',10));
M.push(PN('Solving yields Equation (5) and *F*(*v*) as in Proposition 1. Differentiating *v*{S} with respect to *R*, μ, and σ gives Proposition 3: *k* falls in *R* so *v*{S} rises in *R*; increasing μ raises the discount-like term ρ + μ − *g* and also changes β, and the net effect in the calibrated region is that *v*{S} rises in μ; increasing σ raises β/(β − 1) and therefore *v*{S}.'));
M.push(P('Policy cost *W*_{j} follows by adding the upfront transfer fee *C*_{j} to the expected leak net of the option. Retrain-now costs *C*_{N}. The ACT region is the set of *v* where *W*_{A} is strictly below both *W*_{C} and *C*_{N}. We did not prove that this set is a single interval; we observed that it was in every computed case, including Tables 3 and 6. Γ is the vertical gap, maximized over *v*, between the best alternative and the variable part of *W*_{A}. *C*_{A} < Γ is necessary and sufficient for that gap to accommodate the measured fee at some *v*.'));
M.push(P('The Monte Carlo in Table 5 simulates daily geometric Brownian motion increments with intensity-μ exponential upgrade times, exercises at *v*{S}_{C}, and discounts leaks and the retraining bill at ρ. Agreement with *kv* − *F*(*v*) at *v* = 0.5 and *v* = 2.0 is within one standard error. The *v* = 4.0 discrepancy shrinks when the step is quartered, consistent with overshoot of a discrete grid near the free boundary.'));
M.push(H1('Appendix D. Exploratory adapter-migration data'));
M.push(P('We retrieved public Hugging Face Hub metadata on 29 September 2026 (113 open-model repositories in ten families, 19 generation-to-generation upgrades, 2,857 author–upgrade pairs) and asked whether an author with an adapter on the old generation published one on the new generation within 180 days. Migration was rare (3.3 percent), and a linear probability model shows lower migration when the old generation had lasted longer (−3.8 percentage points per unit of log days, *p* = 0.044). This reduced form cannot test H1, which holds upgrade size and retraining cost fixed: fast-cadence families plausibly ship smaller, cheaper-to-adopt increments, upgrade size is unobserved, the unit is author–generation rather than a retrained adapter, and 19 upgrades are too few for family fixed effects. We report it only as a caution for future empirical tests.'));

return M.filter(x=>x!==null);
}

// ---------------- Assembly (journal order: title page; abstract; keywords; main text; acknowledgments;
// declarations; references; appendices; tables on individual pages) ----------------
const WORDS=process.env.WORDS||'[word count]';
const decl=(withAuthor)=>{
  const out=[];
  const sec=(h,t)=>{out.push(H1(h)); (Array.isArray(t)?t:[t]).forEach(x=>out.push(PN(x)));};
  sec('Acknowledgments','None.');
  sec('Funding','No funding was obtained for this work.');
  sec('Disclosure statement', withAuthor?'The author reports there are no competing interests to declare.':'The authors report there are no competing interests to declare.');
  sec('Declaration of generative AI use','[AUTHOR TO CONFIRM] Generative AI (Claude, Anthropic) was used for language editing, manuscript formatting, and assistance in writing and debugging the experiment code and robustness analyses. The author designed the study, derived and checked the propositions and proofs, verified all code and results, and takes full responsibility for the content.');
  sec('Data availability statement','The code, configuration files, and per-seed measurement results that support the findings of this study are openly available at [repository DOI, e.g., Zenodo or Figshare]. The models and the GSM8K data are publicly available from the Hugging Face Hub; the Hub metadata used in Appendix D are public.');
  sec('Ethics statement','This study used only publicly available models and data and involved no human participants, animals, or non-public data; ethics approval was therefore not required.');
  return out;
};
function assemble(withAuthor){
  const D=[];
  const kv=(k,v)=>new Paragraph({spacing:{after:120,line:360},children:[new TextRun({text:k,bold:true}),new TextRun(v)]});
  D.push(new Paragraph({alignment:AlignmentType.CENTER,spacing:{after:360,line:360},children:[new TextRun({text:TITLE,bold:true,size:28})]}));
  if(withAuthor){
    D.push(kv('Author: ','Ook Lee'));
    D.push(kv('Affiliation: ','Department of Information Systems, Hanyang University, Seoul, Republic of Korea'));
    D.push(kv('ORCID: ','[ORCID iD]'));
    D.push(kv('Corresponding author: ','Ook Lee, Department of Information Systems, Hanyang University, Seoul, Republic of Korea. Email: ooklee@hanyang.ac.kr'));
  }
  D.push(kv('Word count: ',WORDS+' (all text, including references, appendices and tables)'));
  D.push(new Paragraph({children:[new PageBreak()]}));
  D.push(H1('Abstract')); D.push(PN(ABSTRACT));
  D.push(new Paragraph({spacing:{before:240,line:480},children:[new TextRun({text:'Keywords: ',bold:true}),new TextRun(KEYWORDS)]}));
  const B=buildBody();
  for(const x of B){ if(x==='__DECL__'){ decl(withAuthor).forEach(y=>D.push(y));
      if(withAuthor){
        D.push(H1('Author contributions (CRediT)'));
        D.push(PN('Ook Lee: conceptualization; methodology; formal analysis; software; investigation; data curation; visualization; writing – original draft; writing – review and editing.'));
        D.push(H1('Biographical note'));
        D.push(PN('Ook Lee is a Professor in the Department of Information Systems at Hanyang University, Seoul, Korea. He received a PhD in Management of Information Systems from Claremont Graduate University, USA. He was previously a faculty member at the University of Queensland, Australia, the University of Nevada, Las Vegas, USA, and North Carolina A&T State University, USA. His research interests are information systems economics, information systems maintenance, large language models, and critical social theory.'));
      }
    } else D.push(x); }
  for(const t of TABLES){
    D.push(new Paragraph({children:[new PageBreak()]}));
    D.push(new Paragraph({children:runs(t.cap),keepNext:true,spacing:{after:120,line:276}}));
    D.push(realTBL(t.tbl[0],t.tbl[1]));
    if(t.note) D.push(new Paragraph({children:runs(t.note),spacing:{before:120,line:276}}));
  }
  return D;
}

// ---------------- Cover letter ----------------
const C=[];
const cp=t=>C.push(new Paragraph({children:runs(t),spacing:{after:200,line:300}}));
cp('[Date]');
cp('The Editor');
cp('*The Engineering Economist*');
cp('Dear Editor,');
cp('Please consider the enclosed manuscript, “'+TITLE+',” for publication as an Article in *The Engineering Economist*.');
cp('*Why this paper is important.* Firms that fine-tune a vendor’s foundation model own a task-specific asset—an adapter—whose value erodes each time the vendor releases a new base model. After every upgrade the owner faces a classic engineering-economy choice: keep the degraded asset, buy a cheaper partial repair, or pay for full replacement. The paper formulates this as a replacement-timing problem under uncertainty and derives (i) a retraining threshold above static break-even, (ii) the expected cost of each maintenance policy, and (iii) a closed-form reservation price Γ that bounds what a transfer tool is worth. A counterintuitive result follows: holding upgrade size and replacement cost fixed, a faster vendor release cadence delays rather than accelerates replacement.');
cp('*Why it is relevant to readers of The Engineering Economist.* The contribution is a new application of real-options replacement analysis to an asset class that is rapidly entering capital budgets but is not yet priced by standard practice. The decision rule needs only three measurable inputs per upgrade—copy recovery, transfer recovery, and the transfer-to-retrain cost ratio—and we measure them on five open language-model pairs. At measured costs, the rule prescribes partial transfer for one pair and “keep now, replace later” for the other four, illustrating how the framework guides practical maintenance spending.');
cp('The nature of the contribution is a new model with a successful application: closed-form decision results, numerical analysis with Monte Carlo verification, and empirical measurement of the model’s inputs.');
cp('The manuscript has not been published and is not under consideration elsewhere. Both an anonymous manuscript and a manuscript with author details are provided. The author reports there are no competing interests to declare.');
cp('Thank you for your consideration.');
cp('Sincerely,');
cp('Ook Lee');
cp('Department of Information Systems, Hanyang University, Seoul, Republic of Korea');
cp('ooklee@hanyang.ac.kr');

Promise.all([save('01_Manuscript_anonymous.docx',assemble(false)),save('02_Manuscript_with_author_details.docx',assemble(true)),save('03_Cover_letter.docx',C)]).then(()=>console.log('ok'));
