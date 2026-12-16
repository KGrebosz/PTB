function experiment_3(out)
[m,p]=startlab(3,[218 247 270]);
rows=[];
for rate=[80000 200000]
 p.dataRate=rate; p.SF=p.symbolRate/rate;
 p.samplesPerFrame=p.frameSize*p.SF/p.modIndex;
 assignin('base','p',p);
 for g=[2.5 2 1.9 1.8 1.7 1.6 1.5 1.4]
  set_param(blk(m,260),'Gain',num2str(g));
  rng(53);
  o=sim(m,'ReturnWorkspaceOutputs','on');
  [ber,t]=val(o,218); lost=val(o,218,2);
  s=val(o,247); i=val(o,270);
  assert(ber(3,end)==650*(lost(3,end)-lost(2,end)));
  rows(end+1,:)=[rate g t(2)-t(1) s(end) i(end) s(end)-i(end) ber(:,end)' lost(:,end)'];
  disp(rows(end,:));
  save(sprintf('../control%d_%d.mat',rate,round(g*10)),'t','ber','lost','s','i','g','rate','-v7');
  writetable(array2table(rows,'VariableNames',{'bit_s','gain','frame_s','signal_dB','interference_dB','sir_dB','BER','errors','bits','FER','lost','frames'}),fullfile(out,'control.csv'));
 end
end
end
