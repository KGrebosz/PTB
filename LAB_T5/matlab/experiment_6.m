function experiment_6(~)
% Print actual model diagrams before adding logging branches.
for i=[2 5]
 try
  if i==2
   m='zad2'; load_system(m); b=delaycode(m,140,120);
   set_param(b,'DelayLength','2');
  else
   m='zad5_rx'; load_system(m); set_param(blk(m,47),'Commented','through');
  end
  print(['-s' m],'-dpdf','-bestfit',sprintf('../diagram%d.pdf',i));
  bdclose(m);
 catch e
  disp(getReport(e));
 end
end
check_codes;
end
