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
const ABSTRACT='When a vendor upgrades the foundation model on which a firm’s fine-tuned adapter runs, the firm must decide whether to keep using the stale adapter, pay for a cheaper partial transfer, or retrain. We model this maintenance decision as an optimal stopping problem in which upgrades arrive outside the firm’s control. The optimal policy is a value threshold above static break-even, and a closed-form reservation price shows how much a transfer method is worth. Faster release cycles and better portability both delay retraining, and transfer is optimal only for mid-value assets. Measurements on open language models suggest that, at current costs, transfer rarely pays.';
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
'Many firms now build task-specific capabilities by fine-tuning a small adapter on top of a foundation model supplied by a vendor (Hu et al., 2021). The adapter is a valuable asset, but it sits on a platform the firm does not control. Vendors release new base models on their own schedule, and each release changes the internal activations the adapter was trained on. Performance then drops until the firm does one of three things: it reuses the old adapter as it is, adapts it to the new model, or trains a new one from scratch (Sculley et al., 2015; Tiwana et al., 2010). The question managers face is therefore not whether to adopt the platform, which they have already done, but when—and at what price—to repair an asset that an upgrade they did not choose has degraded.',
'Real options theory offers a well-developed way to think about such decisions. It has been used to value flexibility in IT investment and platform adoption under uncertainty and irreversibility (Benaroch, 2002; Benaroch et al., 2006, 2007; Fichman, 2004), and in engineering economy it underlies replacement analysis under technological change (Farzin et al., 1998; Mauer and Ott, 1995). Those studies price the right to start an investment. Our setting is different: the asset is already in use, and the option of interest is the right to postpone an expensive reset while the platform beneath it keeps changing. This difference matters because it overturns a natural intuition. If the size of each upgrade and the cost of retraining are held fixed, a vendor that releases more often makes retraining a stale adapter less urgent, not more, because the next upgrade will make any new adapter stale again soon.',
'This leads to three questions. When should a firm retrain after an upgrade? How much should it be willing to pay for a cheaper transfer method that recovers only part of the lost performance? And how much do inexpensive transfer methods actually recover on real models? We answer the first two with a retraining threshold *v*{S}(*R*), the expected cost *W*_{j}(*v*) of each maintenance policy, and a reservation price Γ(*R*_{A}, *R*_{C}) for transfer. The valuation machinery builds on standard real options results; what is new is the decision it is applied to—copying, partially transferring, or retraining an asset that depends on someone else’s platform—and the resulting price ceiling for transfer tools.',
'To answer the third question, the decision rule needs inputs that a firm can actually measure. For this purpose we specify Anchored Calibration Transfer (ACT), a simple transfer method that keeps the adapter’s up-projection fixed and refits its down-projection from unlabeled task prompts, with a ridge penalty chosen separately for each layer on held-out prompts. ACT serves as a measuring instrument for transfer recovery *R*_{A} and transfer cost *C*_{A}; it is not the theoretical contribution of the paper. In a controlled toy network, ACT outperforms copying at every nonzero level of drift. On five pairs of open language models that share a tokenizer, the same advantage appears only when drift is large, and ACT costs 0.32–0.60 of a full retrain. When these measurements are fed into the decision rule, ACT is optimal for one pair; for the other four, the best policy is to copy now and retrain later.',
'The paper is written for managers who already run adapters in production and for researchers who study platform dependence and IT maintenance (Ramasubbu and Kemerer, 2016; Swanson, 1976; Tiwana et al., 2010). Its practical output is deliberately compact: three quantities to measure after each upgrade, and a policy that tells the firm when retraining is not yet worthwhile.',
].forEach(t=>M.push(P(t)));

M.push(H1('2. Related work'));
M.push(H2('2.1 Adapter maintenance across model upgrades'));
M.push(P('Low-rank adaptation (LoRA) adapters are tied to the base weights on which they were trained (Hu et al., 2021). Two recent methods address this problem directly. LoRASuite transfers existing LoRA weights to an upgraded model using transfer matrices and layer alignment (Li et al., 2025), and Trans-LoRA replaces the original labeled data with synthetic data, motivated by the deprecation of cloud-hosted models (Wang et al., 2024). Both papers propose algorithms, and we do not compete with them on transfer quality. Instead, we ask when a transfer method of a given quality and price is worth using at all, compared with copying or retraining.'));
M.push(H2('2.2 Maintenance of machine learning systems'));
M.push(P('Sculley et al. (2015) argue that machine learning systems in production accumulate hidden technical debt, including costs that arise when their dependencies change. We put a price on one such cost—the retraining forced by a platform upgrade—and show when a partial repair is worth buying.'));
M.push(H2('2.3 Real options, replacement, and technological obsolescence'));
M.push(P('Irreversible investment under uncertainty is classically modelled as an optimal stopping problem: the firm waits beyond the static break-even point because the value of the project may still rise (Dixit and Pindyck, 1994; McDonald and Siegel, 1986). Information systems research has used this structure to value the adoption, staging, and nesting of IT investments (Benaroch, 2002; Benaroch et al., 2006, 2007; Fichman, 2004). These studies ask whether and when to begin. We ask how to keep an installed AI asset working when the platform vendor changes the underlying model. Here the option is the right to defer retraining, and the alternatives are copying and transfer. Although we use option pricing as the analytical engine, the maintenance problem is not a restatement of the adoption problem: the hypotheses we derive concern release cadence, portability, and the use of transfer tools for mid-value assets, not the existence of option value, which is well established.'));
M.push(P('The problem also belongs to the engineering economy literature on equipment replacement. Classical replacement analysis compares a defender, the asset in service, with a challenger, its possible replacement, and has been adapted to settings in which technology keeps improving (Mardin and Arai, 2012). Real options versions of this analysis value the flexibility in replacement timing: volatility in operating costs lengthens the optimal interval between replacements (Mauer and Ott, 1995), and the expected service life of equipment can be derived under uncertain revenues (Kim et al., 2021). When better technologies arrive at random times, a firm may rationally wait for the next one instead of buying the current one, so the option to wait is worth more than the net present value rule suggests (Farzin et al., 1998; Grenadier and Weiss, 1997). Our model shares this structure, with one difference that changes the conclusion. In those models the arrival of a new technology is an opportunity that the firm may choose to take. In ours, the vendor’s upgrade is imposed on the firm and degrades an asset it already owns, so the upgrade rate μ acts as a hazard that raises the effective discount rate from ρ to ρ + μ. Retraining is the replacement decision, copying keeps the degraded defender in service, and transfer is a cheaper partial overhaul whose value we price explicitly.'));
M.push(H2('2.4 IT maintenance and platform dependence'));
M.push(P('Software maintenance has long been recognized as a distinct and substantial cost of managing IT assets (Swanson, 1976), and technical debt shapes how clients and vendors share maintenance over a system’s life (Ramasubbu and Kemerer, 2016). Platforms and their ecosystems coevolve in architecture, governance, and environment (Tiwana et al., 2010). An adapter owner is a complementor on a platform whose evolution it cannot influence, and each vendor release forces a round of adaptive maintenance. Table 1 links the quantities in our model to these constructs.'));
M.push(CAP('Table 1. Mapping of model quantities to managerial and information systems constructs.'));
M.push(TBL([['Model quantity','Managerial interpretation','Related construct'],
 ['μ','Vendor release rate for new base models','Platform evolution (Tiwana et al., 2010)'],
 ['1 − *R*','Value lost when the asset is copied unchanged','Coupling of complement and platform'],
 ['*C*_{N}','Full restore cost, including labor and revalidation','IT maintenance; technical debt'],
 ['*v*, σ','Business value of the adapter and its uncertainty','Option value of IT assets'],
 ['*C*_{A}, *R*_{A}','Price and recovery of a partial repair','Adaptive maintenance (Swanson, 1976)']],[1600,3880,3880]));
M.push(SPACER());

M.push(H1('3. Problem setup'));
M.push(P('Consider an adapter that runs on a base model, and suppose the vendor upgrades the base model at Poisson rate μ per year. At each upgrade the firm chooses one of three policies, and any loss in performance accrues until the next upgrade.'));
M.push(P('*Copy.* Load the old adapter into the new model without change. This costs nothing and achieves recovery *R*_{C}.'));
M.push(P('*Transfer.* Apply a correction that needs little or no new data (ACT in our measurements). This costs *C*_{A} and achieves recovery *R*_{A}.'));
M.push(P('*Retrain.* Train a new adapter on the new model. This costs *C*_{N} and achieves full recovery, *R* = 1.'));
M.push(P('We define the recovery of method *m* as'));
M.push(EQ('*R* = (*L*_{none} − *L*_{m}) / (*L*_{none} − *L*_{retrain}),',1));
M.push(PN('where *L* is the loss on held-out data and “none” denotes the upgraded model without any adapter. Thus *R* = 0 means the adapter adds nothing, and *R* = 1 means it performs as well as a full retrain. A stale adapter therefore loses a fraction 1 − *R* of the value it would otherwise deliver.'));
M.push(P('The annual value *v* that the adapter generates follows a geometric Brownian motion with growth rate *g* and volatility σ, and cash flows are discounted at rate ρ. We express all costs in units of the retraining cost, so that *C*_{N} = 1. We assume throughout that ρ + μ > *g* (Assumption A), which ensures that the discounted value of a stale adapter over one upgrade cycle is finite. After an upgrade, the firm may keep the stale adapter and retrain at any later time before the next upgrade; the choice of that time is the option we value.'));

M.push(H1('4. The maintenance model'));
M.push(P('This section presents the closed-form results that the decision rule requires. The proofs rely on the standard value-matching and smooth-pasting conditions for geometric Brownian motion and are given in Appendix C. The economic building blocks are familiar; the managerial content lies in three objects derived from them: the retraining threshold as a function of recovery, the range of asset values for which transfer is optimal, and the reservation price of a transfer tool.'));
M.push(H2('4.1 Loss coefficient, option value, and threshold'));
M.push(P('Without retraining, a stale adapter with value *v* loses (1 − *R*)*v* per year until the next upgrade. Discounting at rate ρ, with growth *g* and upgrade hazard μ, gives an expected loss proportional to *v* with coefficient'));
M.push(EQ('*k*(*R*) = (1 − *R*) / (ρ + μ − *g*).',2));
M.push(PN('Let β > 1 denote the positive root of'));
M.push(EQ('*Q*(β) = (1/2)σ^2^β(β − 1) + *g*β − (ρ + μ) = 0.',3));
M.push(P('*Proposition 1.* Under Assumption A, the option to retrain at cost *C*_{N} for an adapter operating at recovery *R* is worth'));
M.push(EQ('*F*(*v*) = (*kv*{S} − *C*_{N})(*v*/*v*{S})^β^ for *v* < *v*{S};   *F*(*v*) = *kv* − *C*_{N} for *v* ≥ *v*{S}.',4));
M.push(PN('The expected cost of a policy that keeps this option and pays no transfer fee is therefore *k*(*R*)*v* − *F*(*v*).'));
M.push(P('*Proposition 2.* It is optimal to retrain once the value of the adapter reaches'));
M.push(EQ('*v*{S}(*R*) = [β/(β − 1)] *C*_{N} / *k*(*R*).',5));
M.push(PN('The factor β/(β − 1) > 1 is a markup over the static break-even value. The firm waits beyond break-even because the value of the adapter may still increase.'));
M.push(P('*Proposition 3.* The threshold *v*{S} increases with recovery *R*, because a better copy or transfer loses less value each year. It also increases with upgrade frequency μ, because a stale adapter will be replaced soon in any case, and with volatility σ, because waiting becomes more valuable. Better portability, more frequent upgrades, and greater uncertainty therefore all delay retraining.'));
M.push(H2('4.2 Policy costs and the transfer region'));
M.push(P('*Proposition 4.* Consider a policy *j* with recovery *R*_{j} and transfer cost *C*_{j} that retains the option to retrain. Its expected cost is'));
M.push(EQ('*W*_{j}(*v*) = *C*_{j} + *k*_{j}*v* − *F*_{j}(*v*) for *v* < *v*_{j}{S};   *W*_{j}(*v*) = *C*_{j} + *C*_{N} for *v* ≥ *v*_{j}{S}.',6));
M.push(PN('Retraining immediately costs *C*_{N}. Transfer is therefore optimal for values of *v* at which *W*_{A}(*v*) < min{*W*_{C}(*v*), *C*_{N}}. In every parameterization we computed, this set was a single interval [*v*_{lo}, *v*_{hi}).'));
M.push(H2('4.3 Reservation price of a transfer tool'));
M.push(P('The highest price worth paying for a transfer method with recovery *R*_{A}, when copying achieves *R*_{C}, is'));
M.push(EQ('Γ(*R*_{A}, *R*_{C}) = sup_{v} [min{*W*_{C}(*v*), *C*_{N}} − (*k*_{A}*v* − *F*_{A}(*v*))].',7));
M.push(PN('Transfer is used for at least some asset values if and only if *C*_{A} < Γ. Note that Γ is not an option price. It is the reservation price of an IT service: the most a firm should pay a vendor or an internal team for a transfer tool, given how much value simple copying already preserves. Managers can compute Γ once *R*_{C}, *R*_{A}, and the economic parameters are known.'));

M.push(H1('5. Measuring the three inputs: ACT'));
M.push(P('The decision rule requires three inputs: *R*_{C}, *R*_{A}, and *C*_{A}/*C*_{N}. Copy recovery is easy to measure, since the firm only needs to load the old adapter and evaluate it. Transfer recovery and cost, however, depend on the transfer method. We use ACT so that both numbers come from a clearly specified and reproducible procedure rather than from an unspecified low-cost fix. The algorithmic details and the design of the controlled-drift experiment are given in Appendices A and B.'));
M.push(H2('5.1 Method'));
M.push(P('Consider a single LoRA module. Let *X*_{s} denote the inputs to the module on a set of calibration prompts under the source model, and *X*_{t} the corresponding inputs under the target model. ACT keeps the up-projection *B* fixed and obtains the new down-projection by ridge-regularized least squares (Hoerl and Kennard, 1970):'));
M.push(EQ('*A*_{t} = *A*_{s}(*X*_{s}*X*_{t}^T^ + λ*I*)(*X*_{t}*X*_{t}^T^ + λ*I*)^−1^,   λ = α tr(*X*_{t}*X*_{t}^T^)/*d*,',8));
M.push(PN('where *d* is the input width of the module. As α → ∞, ACT reduces to copying; as α → 0, it fits the calibration data exactly. We choose α separately for each layer from 13 log-spaced values in [10^−3^, 10^3^], using an 80/20 split of the unlabeled prompts. Layers are corrected in order from the input side, so that errors in earlier layers are not passed on to later ones. The cost of ACT consists of forward passes through both models and a small number of *d* × *d* linear solves; we measure it as wall-clock time relative to retraining.'));
M.push(H2('5.2 Controlled drift'));
M.push(P('To study ACT under controlled conditions, we use a four-layer tanh multilayer perceptron of width 32 with a rank-4 LoRA adapter on every layer. An upgrade is simulated by rotating each hidden basis by an angle *s* and adding noise of scale 0.3*s*/√*d*. Table 2 reports recovery on 2,000 test inputs, averaged over five seeds. ACT outperforms copying at every nonzero drift, and the gap widens as *s* increases. The ablations show that what matters is matching the change the adapter induces, not the full layer output. At moderate drift, 32 unlabeled calibration prompts are already sufficient. Across 75 layers, the selected log α is negatively correlated with measured activation drift (Spearman −0.30, *p* = 0.01): layers that moved more receive a weaker anchor.'));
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
M.push(P('For the numerical analysis we set ρ = 0.10, μ = 2, *g* = 0.20, σ = 0.40, and *C*_{N} = 1, which give β = 4.43 and a markup of β/(β − 1) = 1.29. Recovery rates are the seed means reported in Section 7, and *C*_{A} is the median of the pairs’ mean measured cost ratios, 0.359 *C*_{N}. These economic parameters are illustrative; in practice, firms should replace them with their own values.'));
M.push(CAP('Table 3. Optimal policy and reservation price Γ (*C*_{A} = 0.359 *C*_{N}).'));
M.push(TBL([['Pair','RC','RA','v*C','v*A','Optimal policy','Γ'],
['Pythia +10k','0.946','0.946','45.55','45.16','Copy; retrain at v ≥ 45.55','0.00'],
['Pythia +30k','0.925','0.938','32.79','39.36','Copy; retrain at v ≥ 32.79','0.12'],
['Pythia +70k','0.459','0.739','4.54','9.40','Copy < 2.60; ACT mid; retrain ≥ 4.77','0.43'],
['SmolLM2 instr.','0.740','0.741','9.45','9.49','Copy; retrain at v ≥ 9.45','0.00'],
['Qwen2.5 instr.','0.683','0.715','7.74','8.62','Copy; retrain at v ≥ 7.74','0.07']],[1600,780,780,900,900,3600,800]));
M.push(SPACER());
M.push(P('Only for Pythia +70k does Γ exceed the measured *C*_{A}. Transfer is therefore optimal only for this pair, and only for adapters worth between 2.60 and 4.77 times the retraining cost. Where ACT does not improve on copying, Γ is zero and there is nothing worth buying. For the remaining pairs, ACT would have to cost about 0.12 *C*_{N} or 0.07 *C*_{N}—three to five times less than we measured—to be worth using.'));
M.push(P('More frequent upgrades raise both thresholds (Table 4), and higher volatility also delays retraining. As a check on the closed form, we ran a Monte Carlo simulation of the copy policy with 200,000 paths. It matches Proposition 1 within sampling error except close to the threshold, where a daily time step overshoots the boundary; a step four times finer closes the gap (Table 5).'));
M.push(CAP('Table 4. Retraining thresholds for Pythia +70k by upgrade frequency.'));
M.push(TBL([['μ per year','Interval (months)','v*C','v*A'],['0.5','24','1.42','2.94'],['1','12','2.48','5.14'],['2','6','4.54','9.40'],['4','3','8.54','17.68']],[2340,2340,2340,2340]));
M.push(CAP('Table 5. Monte Carlo check of closed-form cost, copy policy, Pythia +70k.'));
M.push(TBL([['Initial v','Simulated cost','Closed form'],['0.5','0.1422 ± 0.0004','0.1423'],['2.0','0.5626 ± 0.0013','0.5615'],['4.0','0.9759 ± 0.0014','0.9717']],[3120,3120,3120]));
M.push(SPACER());
M.push(P('To see what limits transfer in practice, suppose recovery were at the levels observed in the toy network and *C*_{A} were only 0.05 *C*_{N}. Transfer would then be optimal over a wide band of mid-range values at every drift level, with Γ between 0.31 and 0.38 (Table 6). This counterfactual identifies the binding constraint in the real-model study: the problem is the cost of transfer, not a lack of recovery gain.'));
M.push(CAP('Table 6. Policy regions with toy recoveries and *C*_{A} = 0.05 *C*_{N}.'));
M.push(TBL([['Drift','RC','RA','Copy until','ACT until','Retrain from','Γ'],
['0.1','0.996','0.998','46.41','868.42','868.42','0.377'],
['0.2','0.982','0.990','11.32','206.15','206.15','0.371'],
['0.3','0.955','0.975','4.78','82.18','82.18','0.357'],
['0.5','0.846','0.910','1.48','22.98','22.98','0.333'],
['0.8','0.489','0.692','0.47','6.68','6.68','0.312']],[1000,1100,1100,1540,1540,1540,1540]));
M.push(SPACER());

M.push(H1('7. Evidence on real model pairs'));
M.push(P('We measure *R*_{C}, *R*_{A}, and *C*_{A}/*C*_{N} on five pairs of open models that share a tokenizer: three pairs of Pythia checkpoints (Biderman et al., 2023), SmolLM2 base to instruct (Ben Allal et al., 2025), and Qwen2.5 base to instruct (Qwen Team, 2024). The task data are GSM8K question–answer texts (Cobbe et al., 2021). For each pair we train a LoRA adapter on the source model, retrain one on the target model (which defines *C*_{N}), copy the source adapter, apply ACT with 128 unlabeled prompts, and evaluate the negative log-likelihood of held-out responses. Adapters have rank 8 and LoRA α = 16 and cover every linear layer in the decoder blocks. Three seeds vary the data subset, the training order, and the initialization. The models have 160M–500M parameters and were run on a CPU. Appendix A gives the full protocol, and the code is available in the accompanying repository.'));
M.push(CAP('Table 7. Measured recovery and cost (mean ± s.d., 3 seeds).'));
M.push(TBL([['Pair','RC','RA','RA − RC','Seeds ACT > copy','CA / CN'],
['Pythia +10k','0.946 ± 0.018','0.946 ± 0.019','−0.000 ± 0.003','2 of 3','0.324 ± 0.005'],
['Pythia +30k','0.925 ± 0.038','0.938 ± 0.033','+0.013 ± 0.004','3 of 3','0.359 ± 0.008'],
['Pythia +70k','0.459 ± 0.053','0.739 ± 0.038','+0.280 ± 0.028','3 of 3','0.347 ± 0.021'],
['SmolLM2 instr.','0.740 ± 0.051','0.741 ± 0.044','+0.001 ± 0.007','1 of 3','0.604 ± 0.046'],
['Qwen2.5 instr.','0.683 ± 0.020','0.715 ± 0.011','+0.033 ± 0.014','3 of 3','0.531 ± 0.047']],[1640,1540,1540,1640,1360,1640]));
M.push(SPACER());
M.push(P('The size of the drift determines how much transfer can gain. Along the Pythia series, additional pretraining steps increase drift, and the gap between ACT and copying grows from zero to +0.28. At +70k steps, copying recovers 0.459 of the retraining gain while ACT recovers 0.739, and ACT wins on all three seeds. Base-to-instruct upgrades produce a different kind of shift: copying already recovers 0.68–0.74, and a linear realignment of the down-projection adds little, especially for SmolLM2. We do not offer a general explanation of why instruction tuning resists this correction.'));
M.push(P('ACT is also much more expensive than the 0.05 *C*_{N} assumed in the counterfactual above. The seed-mean ratio *C*_{A}/*C*_{N} ranges from 0.32 to 0.60, with a median of 0.359. Given seed standard deviations of 0.01–0.05, differences in recovery of a few thousandths should not be interpreted. Recovery here is measured by negative log-likelihood, not by the accuracy of generated answers. Including data preparation and revalidation labor in *C*_{N} would lower the measured cost ratio and widen the region in which ACT is optimal. The results may not carry over to models with billions of parameters or to training on GPUs.'));

M.push(P('*Labor in the retraining cost.* The measured ratio *C*_{A}/*C*_{N} counts computation only. In practice, retraining also requires labeled data and revalidation, which take staff time. Let *m* denote the ratio of the full retraining cost, including this labor, to the cost of retraining computation. Because ACT needs no labeled data, its cost remains purely computational, and *C*_{A}/*C*_{N} falls to the measured ratio divided by *m*. Table 8 applies this adjustment using each pair’s own measured ratio. The transfer region widens as *m* grows: for Pythia +70k it expands from [2.49, 4.87) at *m* = 1 to [0.24, 8.16) at *m* = 10, while Pythia +30k enters the transfer region at *m* = 3 and Qwen2.5 at *m* = 10. Pythia +10k and SmolLM2 never do, because their Γ is essentially zero—when transfer recovers nothing beyond copying, no price makes it worth buying. If ACT must also bear a quarter of the non-computational labor (for revalidation), only Pythia +70k retains a transfer region, [1.79, 5.60) at *m* = 10. The qualitative conclusion—that transfer pays only when drift is large and copy recovery is low—is therefore robust to how labor is treated.'));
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
M.push(P('The model reduces to a simple procedure. After each upgrade, the firm estimates three numbers: copy recovery *R*_{C}, transfer recovery *R*_{A}, and the cost ratio *C*_{A}/*C*_{N}. If *C*_{A} < Γ(*R*_{A}, *R*_{C}), it should transfer mid-value adapters, copy low-value ones, and retrain those whose value lies above the transfer band. If *C*_{A} ≥ Γ, the transfer tool is not worth using. The copy should always be tested first: in the two Pythia pairs with smaller drift, copying already recovered 0.93–0.95 of the retraining gain, leaving transfer almost nothing to add. It also helps to express adapter value as a multiple of the retraining cost; with our illustrative parameters, the threshold for retraining a copied adapter ranges from 4.5 to 45 times *C*_{N}. Finally, the firm should count the full cost of retraining. Including labor in *C*_{N} lowers *C*_{A}/*C*_{N} and can move a pair into the region where transfer pays.'));
M.push(H2('8.2 Implications for research'));
M.push(P('The paper extends the real options perspective from the adoption of IT assets to the maintenance of complementary assets under platform dependence, with the vendor’s upgrade rate μ acting as a source of exogenous risk. Propositions 3 and 4 yield three testable hypotheses.'));
M.push(P('*H1 (release cadence).* Holding asset value, upgrade size, and retraining cost fixed, a faster vendor release rate leads to fewer upgrades that trigger retraining.'));
M.push(P('*H2 (portability).* The more value an asset retains when copied (higher *R*_{C}), the higher the value at which its owner chooses to retrain.'));
M.push(P('*H3 (mid-value assets).* Adaptive transfer is used mainly for assets of intermediate value; low-value assets are copied and high-value assets are retrained.'));
M.push(P('H1 is a ceteris paribus prediction and runs against intuition. It is also difficult to test with observational platform data unless the size of each upgrade can be measured. Appendix D reports an exploratory analysis of public adapter metadata that illustrates this difficulty.'));
M.push(H2('8.3 Limitations'));
M.push(P('The study has several limitations. The economic parameters are illustrative. Recovery is measured by negative log-likelihood on models with 160M–500M parameters, using three seeds and 500 training examples. The cost ratio *C*_{A}/*C*_{N} counts computation time only, although Table 8 shows that the conclusions are robust to adding labor. The model assumes that each method has a fixed recovery rate, that retraining takes effect immediately, and that upgrades arrive independently according to a Poisson process. In reality, upgrades vary in size, and a firm may learn *R* only after it has attempted a transfer. ACT also requires activations from both models and a shared tokenizer, which rules out upgrades that change the vocabulary or the architecture. Finally, our claim that the transfer region is a single interval rests on numerical evidence rather than a proof.'));

M.push(H1('9. Conclusion'));
M.push(P('After a vendor upgrade, the key question for the owner of an adapter is often when not to retrain. Our answer is a retraining threshold that lies above static break-even, together with a reservation price for any cheaper repair. Transfer is worth buying only when it recovers enough value, costs little enough, and the asset falls within a mid-value band. Among the open-model pairs we measured, all three conditions hold only once; in the other cases, the best policy is to copy the adapter and wait. Whether cheaper or more effective transfer methods will change this verdict is an empirical question, and the same three measurements can answer it as methods improve.'));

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
'Farzin, Y.H., Huisman, K.J.M. and Kort, P.M. (1998) Optimal timing of technology adoption. *Journal of Economic Dynamics and Control*, 22(5), 779–799.',
'Fichman, R.G. (2004) Real options and IT platform adoption: implications for theory and practice. *Information Systems Research*, 15(2), 132–154.',
'Grenadier, S.R. and Weiss, A.M. (1997) Investment in technological innovations: an option pricing approach. *Journal of Financial Economics*, 44(3), 397–416.',
'Hoerl, A.E. and Kennard, R.W. (1970) Ridge regression: biased estimation for nonorthogonal problems. *Technometrics*, 12(1), 55–67.',
'Hu, E.J., Shen, Y., Wallis, P., et al. (2021) LoRA: low-rank adaptation of large language models. arXiv preprint arXiv:2106.09685.',
'Kim, K.-T., An, D. and Lee, D.-J. (2021) Economic service life of equipment under uncertain revenues: a real options approach. *The Engineering Economist*, 66(3), 245–261.',
'Li, Y., Meng, F., Zhang, M., Zhu, S., Wang, S. and Xu, M. (2025) LoRASuite: efficient LoRA adaptation across large language model upgrades. arXiv preprint arXiv:2505.13515.',
'Mardin, F. and Arai, T. (2012) Capital equipment replacement under technological change. *The Engineering Economist*, 57(2), 119–129.',
'Mauer, D.C. and Ott, S.H. (1995) Investment under uncertainty: the case of replacement investment decisions. *Journal of Financial and Quantitative Analysis*, 30(4), 581–605.',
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
M.push(P('This appendix describes the protocol summarized in Section 7 in enough detail for *R*_{C}, *R*_{A}, and *C*_{A}/*C*_{N} to be reproduced. The design is the same for every pair, and interrupted runs resume from saved results for each pair.'));
M.push(H2('A.1 Task, data, and splits'));
M.push(P('All pairs use GSM8K question–answer texts (Cobbe et al., 2021). Each run uses 500 examples for training, 200 for evaluation, and 128 unlabeled prompts for ACT calibration, and sequences are truncated at 256 tokens. Seed 0 is the original run, in which the data subset is fixed and the adapter initialization is not seeded. Seeds 1 and 2 resample the training, calibration, and evaluation subsets, reshuffle the training order, and reseed the adapter initialization.'));
M.push(H2('A.2 Models and adapters'));
M.push(P('All pairs share a tokenizer and require no access approval: Pythia-160M at training steps 133k→143k (+10k), 113k→143k (+30k), and 73k→143k (+70k); SmolLM2-360M base→instruct; and Qwen2.5-0.5B base→instruct. LoRA adapters of rank 8 with α = 16 are attached to every linear layer in the decoder blocks. Training runs for 300 steps with a batch size of 4 and a learning rate of 5 × 10^−4^.'));
M.push(H2('A.3 Conditions and timing'));
M.push(P('We evaluate five conditions using the negative log-likelihood of held-out responses: no adapter (the upgraded model alone), copy, ACT, retrain, and, as a reference during development, the source model with its own adapter. The ratio of the wall-clock time of ACT to that of retraining defines *C*_{A}/*C*_{N}. Across 15 runs on a CPU, ACT took 2.0–14.7 minutes and retraining took 6.1–26.7 minutes. Recovery is computed as in Equation (1).'));
M.push(H2('A.4 What this protocol does not measure'));
M.push(P('The protocol does not score generated answers, human utility, or safety. It does not include the labor of acquiring labeled data or revalidating models in *C*_{N}, and it does not cover upgrades that change the vocabulary or the architecture. These omissions bias *C*_{A}/*C*_{N} upward and shrink the region in which ACT is optimal, which makes our conclusion that transfer is rarely optimal at measured cost conservative.'));
M.push(H1('Appendix B. Toy simulation design'));
M.push(P('The source network is a four-layer tanh multilayer perceptron of width 32, with a rank-4 LoRA adapter on every layer. An upgrade rotates each hidden basis by an angle *s* (the drift) and adds Gaussian noise of scale 0.3*s*/√*d*. The input and output bases are held fixed, mirroring a shared tokenizer. Adapters are trained on 2,000 labeled examples, and ACT uses 256 unlabeled inputs unless stated otherwise in the calibration-size experiment. Recovery is measured on 2,000 held-out inputs and averaged over five seeds.'));
M.push(P('Table 2 also reports two ablations: (i) an independent per-layer correction, which does not pass corrected activations on to later layers, and (ii) full-output matching, which fits the entire layer output rather than the change induced by the adapter. Full-output matching breaks down as drift grows and eventually yields negative recovery. In a calibration-size experiment at *s* = 0.3, ACT beats copying on 4 of 5 seeds with 8 or 16 prompts and on all 5 seeds with 32 or more, and *R*_{A} rises from 0.956 at *n* = 8 to 0.977 at *n* = 1,024. A fixed α = 10^5^ reproduces copying (*R*_{A} = 0.955), while α between 10^−3^ and 10^−1^ yields 0.975–0.976.'));
M.push(H1('Appendix C. Proof sketches'));
M.push(P('The setting is standard. The value *v* follows d*V* = *gV* d*t* + σ*V* d*Z* and is reset at the first event of a Poisson process with intensity μ; cash flows are discounted at ρ, and Assumption A holds. A stale adapter loses (1 − *R*)*v* per year. Integrating the expected discounted loss until the next upgrade yields Equation (2).'));
M.push(P('The firm can stop at any time and pay *C*_{N} to restore *R* = 1. Let *F*(*v*) denote the value of this option. In the continuation region, the generator of *v*, together with the Poisson arrival that ends the option, gives'));
M.push(EQ('(1/2)σ^2^*v*^2^*F*″ + *gvF*′ − (ρ + μ)*F* + μ · 0 = 0',9));
M.push(PN('where the last term reflects that the option is lost if a new upgrade arrives before exercise and forces a new decision. The value after such an upgrade enters through the policy-cost recursion of Section 4, so the single-cycle problem prices the wait until either exercise or the next upgrade. The solution that remains finite at *v* = 0 is *Av*^β^, where β > 1 solves Equation (3).'));
M.push(P('Value matching and smooth pasting at *v*{S} give'));
M.push(EQ('*A*(*v*{S})^β^ = *kv*{S} − *C*_{N},   β*A*(*v*{S})^β−1^ = *k*.',10));
M.push(PN('Solving these two conditions yields Equation (5) and the expression for *F*(*v*) in Proposition 1. Proposition 3 follows by differentiating *v*{S} with respect to *R*, μ, and σ. Because *k* decreases in *R*, *v*{S} increases in *R*. An increase in μ raises the effective discount term ρ + μ − *g* and also changes β; in the calibrated region the net effect is that *v*{S} increases in μ. An increase in σ raises β/(β − 1) and therefore *v*{S}.'));
M.push(P('The policy cost *W*_{j} is obtained by adding the upfront transfer fee *C*_{j} to the expected loss net of the option value, and retraining immediately costs *C*_{N}. The ACT region is the set of values *v* at which *W*_{A} lies strictly below both *W*_{C} and *C*_{N}. We have not proved that this set is a single interval, but it was one in every case we computed, including those in Tables 3 and 6. Γ is the largest vertical gap, over all *v*, between the better alternative and the variable part of *W*_{A}, so *C*_{A} < Γ is necessary and sufficient for the measured fee to fit within that gap for some *v*.'));
M.push(P('The Monte Carlo simulation in Table 5 uses daily increments of geometric Brownian motion and exponentially distributed upgrade times with rate μ, exercises the option at *v*{S}_{C}, and discounts both the losses and the retraining cost at ρ. At *v* = 0.5 and *v* = 2.0, the simulated cost agrees with *kv* − *F*(*v*) to within one standard error. The discrepancy at *v* = 4.0 shrinks when the time step is divided by four, which is consistent with a discrete grid overshooting the free boundary.'));
M.push(H1('Appendix D. Exploratory adapter-migration data'));
M.push(P('We collected public metadata from the Hugging Face Hub on 29 September 2026, covering 113 open-model repositories in ten model families, 19 upgrades from one generation to the next, and 2,857 author–upgrade pairs. For each pair, we asked whether an author who had published an adapter for the old generation published one for the new generation within 180 days. Such migration was rare (3.3 percent), and a linear probability model shows lower migration when the old generation had been available longer (−3.8 percentage points per unit of log days, *p* = 0.044). This reduced-form result cannot test H1, which holds upgrade size and retraining cost fixed. Model families that release frequently probably ship smaller increments that are cheaper to adopt; upgrade size is not observed; the unit of analysis is an author and a generation rather than a specific adapter being retrained; and 19 upgrades are too few for family fixed effects. We therefore report this analysis only as a caution for future empirical work.'));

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
  sec('Declaration of generative AI use','Generative AI (Claude, Anthropic) was used for language editing, manuscript formatting, and assistance in writing and debugging the experiment code and robustness analyses. The author designed the study, derived and checked the propositions and proofs, verified all code and results, and takes full responsibility for the content.');
  sec('Data availability statement','The code, configuration files, and per-seed measurement results that support the findings of this study are openly available at [repository DOI, e.g., Zenodo or Figshare]. The deposit contains the exact code versions that produced the reported results and the output file of every model pair and seed. The models and the GSM8K data are publicly available from the Hugging Face Hub; the Hub metadata used in Appendix D are public.');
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
cp('*Why this paper matters.* Firms that fine-tune a vendor’s foundation model own a task-specific asset—an adapter—whose value erodes every time the vendor releases a new base model. After each upgrade the firm faces a classic engineering economy decision: keep using the degraded asset, pay for a cheaper partial repair, or replace it. We formulate this as a replacement-timing problem under uncertainty and derive three results: a retraining threshold that lies above static break-even, the expected cost of each maintenance policy, and a closed-form reservation price that bounds how much a transfer tool is worth. One implication runs against intuition: when upgrade size and replacement cost are held fixed, a faster vendor release cycle delays replacement rather than hastening it.');
cp('*Why it suits The Engineering Economist.* The paper applies real options replacement analysis to a new class of asset that is quickly entering capital budgets but is not yet priced by standard practice. The decision rule needs only three quantities that a firm can measure after each upgrade—how much value copying preserves, how much a transfer method recovers, and the ratio of transfer cost to retraining cost. We measure these on pairs of open language models and show how the rule guides maintenance spending: at measured costs, partial transfer pays for one pair, while for the others the best policy is to keep the old adapter now and retrain later.');
cp('In short, the paper offers a new model together with an application: closed-form decision results, a numerical analysis checked by Monte Carlo simulation, and empirical measurements of the model’s inputs.');
cp('The manuscript has not been published and is not under consideration elsewhere. Both an anonymous manuscript and a manuscript with author details are provided. The author reports there are no competing interests to declare.');
cp('Thank you for your consideration.');
cp('Sincerely,');
cp('Ook Lee');
cp('Department of Information Systems, Hanyang University, Seoul, Republic of Korea');
cp('ooklee@hanyang.ac.kr');

Promise.all([save('01_Manuscript_anonymous.docx',assemble(false)),save('02_Manuscript_with_author_details.docx',assemble(true)),save('03_Cover_letter.docx',C)]).then(()=>console.log('ok'));
