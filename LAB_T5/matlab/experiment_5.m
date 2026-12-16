function experiment_5(out)
% No hardware model is loaded. Parameters come from the supplied init script.
m='zad5_rx'; load_system(m); set_param(m,'InitFcn','');
if ispc && ~isempty(getenv('MW_MINGW64_LOC')), set_param(m,'SimCustomCompilerFlags','-std=gnu17'); end
fs=evalin('base','plutoSamplingRate'); fc=evalin('base','plutoCenterFrequency');
bits=evalin('base','frameBits1'); ref=evalin('base','payloadBits1');
assert(fs==200000 && numel(bits)==726);
q=pskmod(bits,4,pi/4,'gray','InputType','bit');
N=15*fs; n=(0:N-1)';
wc=comm.WalshCode('Length',16,'Index',6,'SamplesPerFrame',16);
w=wc(); chips=repelem(repmat(q,ceil(N/8/numel(q)/10),1),10);
chips=chips.*w(1+mod((0:numel(chips)-1)',16));
h=rcosdesign(.5,10,8,'sqrt');
base=upfirdn(chips,h,8); base=[zeros(3,1);base(1:N-3)];
rng(53); noise=sqrt(mean(abs(base).^2)/2/10^(25/10))*(randn(N,1)+1j*randn(N,1));
tap(m,[103 193 165 107 197 184]);
% Mute console output only. Log all ASCII codes directly at converter 184.
set_param(blk(m,185),'Commented','on');
set_param(m,'SignalLogging','on','SignalLoggingName','logsout');
for id=[227 29 36 48 47 56]
 ph=get_param(blk(m,id),'PortHandles');
 set_param(ph.Outport(1),'DataLogging','on','DataLoggingNameMode','Custom','DataLoggingName',sprintf('stage%d',id));
end
states={'off','off','off';'through','off','off';'off','off','through'};
for df=[0 37 350]
 fn=sprintf('synthetic_%d.bb',df);
 y=base.*exp(1j*(.32+2*pi*df*n/fs))+noise;
 writer=comm.BasebandFileWriter(fn,fs,fc); writer(y); release(writer);
 set_param(blk(m,227),'Filename',fn);
 for v=1:3
  ids=[36 48 47];
  for k=1:3
   b=blk(m,ids(k)); set_param(b,'Commented',states{v,k});
  end
  for k=1:3
   b=blk(m,ids(k)); assert(strcmp(get_param(b,'Commented'),states{v,k}));
   fprintf('%s %s\n',b,states{v,k});
  end
  o=sim(m,'ReturnWorkspaceOutputs','on');
  stages=o.logsout;
  record=struct();
  for name={'v103_3','v103_2','v193_1','v165_1','v184_1','v197_1'}
   record.(name{1})=o.get(name{1});
  end
  save(sprintf('../rx%d_%d.mat',df,v),'stages','ref','record','-v7.3');
  fprintf('Saved %d Hz variant %d\n',df,v);
 end
end
end
