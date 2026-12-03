import sys,zipfile,shutil,re
src=sys.argv[1]; tmp=src+'.tmp'
zin=zipfile.ZipFile(src); zout=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data=zin.read(it.filename)
    if it.filename=='word/document.xml':
        x=data.decode()
        sect='<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/><w:lnNumType w:countBy="1" w:restart="continuous"/><w:pgNumType w:start="1"/><w:cols w:space="720"/></w:sectPr>'
        x,n=re.subn(r'<w:sectPr[ >].*?</w:sectPr>(?=</w:body>)',sect,x,flags=re.S)
        if n==0: x=x.replace('</w:body>',sect+'</w:body>')
        data=x.encode()
    zout.writestr(it,data)
zout.close(); shutil.move(tmp,src)
