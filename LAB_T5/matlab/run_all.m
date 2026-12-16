function run_all(tasks)
% Run in a separate MATLAB -batch process (the supplied init clears base).
if nargin==0, tasks=1:7; end
root=fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root,'matlab'));
old=pwd; restore=onCleanup(@()cd(old));
cd(fullfile(root,'.lokalne','modele'));
verify_environment;
failed=[];
for i=tasks
    cache=fullfile(root,'.lokalne',sprintf('cache%d',i));
    Simulink.fileGenControl('set','CacheFolder',cache,'CodeGenFolder',cache,'createDir',true);
    out=fullfile(root,'wyniki',sprintf('zad%d',i));
    if i==6 || i==7, out=fullfile(root,'wyniki','zad5'); end
    if ~isfolder(out), mkdir(out); end
    try
        rng(53);
        feval(sprintf('experiment_%d',i),out);
        fprintf('OK zad%d\n',i);
    catch err
        failed(end+1)=i;
        disp(getReport(err,'extended','hyperlinks','off'));
        for k=1:numel(err.cause), disp(err.cause{k}.message); end
        fprintf('FAILED zad%d\n',i);
    end
    bdclose('all');
end
assert(isempty(failed),'Failed experiments: %s', mat2str(failed));
end
