// Compacta .tga com RLE (sem perda) e .dds sem compressao em DXT1/DXT5 (com medida de qualidade).
// Uso: compacta tga|dds|png lista.txt pastaSaida   (lista: origem|nome relativo[|DXT1 ou DXT5])
using System; using System.IO; using System.Collections.Generic; using System.Threading.Tasks; using System.Linq; using System.Globalization;
static class P {
 static int I(byte[] b,int o){return BitConverter.ToInt32(b,o);}
 // ---------- TGA
 static bool Eq(byte[] d,int a,int b,int px){for(int k=0;k<px;k++) if(d[a+k]!=d[b+k]) return false; return true;}
 static byte[] Dec(byte[] r,int off,int px,int n,out int fim){var d=new byte[n];int i=off,o=0;while(o<n){int c=r[i++],k=(c&127)+1;if((c&128)!=0){for(int q=0;q<k;q++){Array.Copy(r,i,d,o,px);o+=px;}i+=px;}else{Array.Copy(r,i,d,o,k*px);i+=k*px;o+=k*px;}}fim=i;return d;}
 static string Tga(string a,string s){
  var b=File.ReadAllBytes(a); if(b[2]!=2||b[1]!=0||(b[16]!=24&&b[16]!=32)) return "fora";
  int w=b[12]|b[13]<<8,h=b[14]|b[15]<<8,px=b[16]/8,off=18+b[0],n=w*h*px; if(b.Length<off+n) return "curto";
  var o=new List<byte>(b.Length); for(int i=0;i<off;i++) o.Add(b[i]); o[2]=10;
  for(int y=0;y<h;y++){int L=off+y*w*px,x=0; while(x<w){int j=x+1; while(j<w&&j-x<128&&Eq(b,L+j*px,L+x*px,px)) j++;
    if(j-x>=2){o.Add((byte)(0x80|(j-x-1)));for(int k=0;k<px;k++)o.Add(b[L+x*px+k]);x=j;continue;}
    j=x+1; while(j<w&&j-x<128&&!(j+1<w&&Eq(b,L+(j+1)*px,L+j*px,px))) j++;
    o.Add((byte)(j-x-1)); for(int k=x*px;k<j*px;k++) o.Add(b[L+k]); x=j;}}
  int fimP=o.Count; for(int i=off+n;i<b.Length;i++) o.Add(b[i]); var r=o.ToArray();
  if(b.Length>=26+off+n&&System.Text.Encoding.ASCII.GetString(b,b.Length-18,16)=="TRUEVISION-XFILE"){ // o rodape guarda posicoes
    int dif=fimP-(off+n); for(int q=0;q<2;q++){int p=b.Length-26+4*q,v=I(b,p); if(v!=0){ if(v<off+n||v>=b.Length-26) return "rodape estranho"; if(q==0&&(b[v]!=0xEF||b[v+1]!=1)) return "extensao estranha";
      if(q==0) for(int z=482;z<494;z+=4) if(I(b,v+z)!=0) return "ponteiro interno";
      Array.Copy(BitConverter.GetBytes(v+dif),0,r,r.Length-26+4*q,4);} } }
  int fim; var d=Dec(r,off,px,n,out fim); if(fim!=fimP) return "conferencia"; for(int i=0;i<n;i++) if(d[i]!=b[off+i]) return "conferencia";
  if(r.Length>=b.Length) return "nao diminui"; Directory.CreateDirectory(Path.GetDirectoryName(s)); File.WriteAllBytes(s,r); return "ok|"+b.Length+"|"+r.Length; }
 // ---------- DXT
 static int Q(double v,int m){v=v*m/255.0;int r=(int)Math.Floor(v+0.5);return r<0?0:r>m?m:r;}
 static ushort P565(double r,double g,double b){return (ushort)(Q(r,31)<<11|Q(g,63)<<5|Q(b,31));}
 static void U(ushort c,int[] o){int r=c>>11,g=c>>5&63,b=c&31;o[0]=r<<3|r>>2;o[1]=g<<2|g>>4;o[2]=b<<3|b>>2;}
 static double Cor(int[] px,double[] w,ushort c0,ushort c1,int[] idx,double lim){ // c0>c1: 4 cores
  int[] a=new int[3],b=new int[3];U(c0,a);U(c1,b);var pal=new int[12];for(int k=0;k<3;k++){pal[k]=a[k];pal[3+k]=b[k];pal[6+k]=(2*a[k]+b[k])/3;pal[9+k]=(a[k]+2*b[k])/3;}
  double e=0;for(int i=0;i<16;i++){double m=1e18;for(int q=0;q<4;q++){double dr=px[i*4]-pal[q*3],dg=px[i*4+1]-pal[q*3+1],db=px[i*4+2]-pal[q*3+2];double t=dr*dr+dg*dg+db*db;if(t<m){m=t;idx[i]=q;}}e+=m*w[i];if(e>=lim)return 1e18;}return e;}
 static void BlocoCor(int[] px,double[] w,byte[] o,int p){
  double sw=0;var c=new double[3];for(int i=0;i<16;i++){sw+=w[i];for(int k=0;k<3;k++)c[k]+=px[i*4+k]*w[i];}for(int k=0;k<3;k++)c[k]/=sw;
  var cv=new double[6];for(int i=0;i<16;i++){double r=px[i*4]-c[0],g=px[i*4+1]-c[1],b=px[i*4+2]-c[2];cv[0]+=w[i]*r*r;cv[1]+=w[i]*r*g;cv[2]+=w[i]*r*b;cv[3]+=w[i]*g*g;cv[4]+=w[i]*g*b;cv[5]+=w[i]*b*b;}
  double vx=1,vy=1.1,vz=0.9;for(int it=0;it<12;it++){double x=cv[0]*vx+cv[1]*vy+cv[2]*vz,y=cv[1]*vx+cv[3]*vy+cv[4]*vz,z=cv[2]*vx+cv[4]*vy+cv[5]*vz;double l=Math.Sqrt(x*x+y*y+z*z);if(l<1e-9)break;vx=x/l;vy=y/l;vz=z/l;}
  double lo=1e9,hi=-1e9;for(int i=0;i<16;i++){double t=(px[i*4]-c[0])*vx+(px[i*4+1]-c[1])*vy+(px[i*4+2]-c[2])*vz;if(t<lo)lo=t;if(t>hi)hi=t;}
  double best=1e18;ushort b0=0,b1=0;var bi=new int[16];var id=new int[16];
  Action<ushort,ushort> tenta=(x,y)=>{if(x<y){var t=x;x=y;y=t;}double e=Cor(px,w,x,y,id,best);if(e<best){best=e;b0=x;b1=y;Array.Copy(id,bi,16);}};
  foreach(double f in new[]{0.0,0.03,0.0625}){double l=lo+(hi-lo)*f,h=hi-(hi-lo)*f;tenta(P565(c[0]+vx*h,c[1]+vy*h,c[2]+vz*h),P565(c[0]+vx*l,c[1]+vy*l,c[2]+vz*l));}
  // cor media com vizinhos: blocos quase lisos
  for(int it=0;it<8;it++){ double antes=best;
   double aa=0,ab=0,bb=0;var ax=new double[3];var bx=new double[3];double[] T={1,0,2/3.0,1/3.0};
   for(int i=0;i<16;i++){double a=T[bi[i]],b=1-a;aa+=w[i]*a*a;ab+=w[i]*a*b;bb+=w[i]*b*b;for(int k=0;k<3;k++){ax[k]+=w[i]*a*px[i*4+k];bx[k]+=w[i]*b*px[i*4+k];}}
   double det=aa*bb-ab*ab;if(Math.Abs(det)>1e-9){var u=new double[3];var v=new double[3];for(int k=0;k<3;k++){u[k]=(ax[k]*bb-bx[k]*ab)/det;v[k]=(bx[k]*aa-ax[k]*ab)/det;}tenta(P565(u[0],u[1],u[2]),P565(v[0],v[1],v[2]));}
   ushort s0=b0,s1=b1;int[] passo={1,1<<5,1<<11},mx={31,63<<5,31<<11};
   for(int e=0;e<2;e++)for(int k=0;k<3;k++)for(int s=-1;s<=1;s+=2){ushort z=e==0?s0:s1;int comp=z&mx[k];if(s<0?comp==0:comp==mx[k])continue;ushort nz=(ushort)(z+s*passo[k]);if(e==0)tenta(nz,s1);else tenta(s0,nz);
     // as duas pontas juntas
     int c2=(e==0?s1:s0)&mx[k];if(!(s>0?c2==0:c2==mx[k])){ushort o2=(ushort)((e==0?s1:s0)-s*passo[k]);if(e==0)tenta(nz,o2);else tenta(o2,nz);}}
   if(best>=antes)break;}
  if(b0==b1){for(int i=0;i<16;i++)bi[i]=0;}
  o[p]=(byte)b0;o[p+1]=(byte)(b0>>8);o[p+2]=(byte)b1;o[p+3]=(byte)(b1>>8);uint m2=0;for(int i=0;i<16;i++)m2|=(uint)bi[i]<<(2*i);Array.Copy(BitConverter.GetBytes(m2),0,o,p+4,4);}
 static int[] PalA(int a,int b){var r=new int[8];r[0]=a;r[1]=b;if(a>b)for(int i=1;i<7;i++)r[i+1]=((7-i)*a+i*b)/7;else{for(int i=1;i<5;i++)r[i+1]=((5-i)*a+i*b)/5;r[6]=0;r[7]=255;}return r;}
 static void BlocoAlfa(int[] px,byte[] o,int p){int lo=255,hi=0,l2=255,h2=0;for(int i=0;i<16;i++){int a=px[i*4+3];lo=Math.Min(lo,a);hi=Math.Max(hi,a);if(a!=0&&a!=255){l2=Math.Min(l2,a);h2=Math.Max(h2,a);}}
  long best=long.MaxValue;int ba=0,bb=0;var bi=new int[16];var id=new int[16];
  Action<int,int> tenta=(a,b)=>{if(a<0||b<0||a>255||b>255)return;var pl=PalA(a,b);long e=0;for(int i=0;i<16;i++){int v=px[i*4+3],m=int.MaxValue;for(int q=0;q<8;q++){int d=(v-pl[q])*(v-pl[q]);if(d<m){m=d;id[i]=q;}}e+=m;if(e>=best)return;}best=e;ba=a;bb=b;Array.Copy(id,bi,16);};
  if(l2>h2)tenta(0,255);else for(int x=0;x<=4;x++)for(int y=0;y<=4;y++)tenta(Math.Min(l2+x,h2),Math.Max(h2-y,l2));
  if(best>0&&hi>lo)for(int x=0;x<=6;x++)for(int y=0;y<=6;y++)if(hi-y>lo+x)tenta(hi-y,lo+x);
  if(best>0)tenta(lo,hi);
  o[p]=(byte)ba;o[p+1]=(byte)bb;ulong m2=0;for(int i=0;i<16;i++)m2|=(ulong)bi[i]<<(3*i);for(int i=0;i<6;i++)o[p+2+i]=(byte)(m2>>(8*i));}
 static byte[] Codifica(byte[] c,int w,int h,bool d5){int bw=(w+3)/4,bh=(h+3)/4,t=d5?16:8;var o=new byte[bw*bh*t];
  Parallel.For(0,bh,by=>{var px=new int[64];var wt=new double[16];for(int bx=0;bx<bw;bx++){for(int i=0;i<16;i++){int x=Math.Min(bx*4+i%4,w-1),y=Math.Min(by*4+i/4,h-1),q=(y*w+x)*4;bool fora=bx*4+i%4>=w||by*4+i/4>=h;for(int k=0;k<4;k++)px[i*4+k]=c[q+k];wt[i]=(fora?0.001:1)*(d5?px[i*4+3]+4:255);}
    int p=(by*bw+bx)*t;if(d5){BlocoAlfa(px,o,p);p+=8;}BlocoCor(px,wt,o,p);}});return o;}
 public static byte[] Decod(byte[] s,int off,int w,int h,string f){int bw=(w+3)/4,bh=(h+3)/4,t=f=="DXT1"?8:16;var o=new byte[w*h*4];
  for(int by=0;by<bh;by++)for(int bx=0;bx<bw;bx++){int p=off+(by*bw+bx)*t;var al=new int[16];if(t==8)for(int i=0;i<16;i++)al[i]=255;else{if(f=="DXT5"){var pl=PalA(s[p],s[p+1]);ulong m=0;for(int i=0;i<6;i++)m|=(ulong)s[p+2+i]<<(8*i);for(int i=0;i<16;i++)al[i]=pl[(int)(m>>(3*i)&7)];}else for(int i=0;i<16;i++)al[i]=(s[p+i/2]>>(4*(i&1))&15)*17;p+=8;}
   ushort c0=BitConverter.ToUInt16(s,p),c1=BitConverter.ToUInt16(s,p+2);uint ix=BitConverter.ToUInt32(s,p+4);int[] a=new int[3],b=new int[3];U(c0,a);U(c1,b);bool q4=c0>c1||t==16;
   for(int i=0;i<16;i++){int x=bx*4+i%4,y=by*4+i/4;if(x>=w||y>=h)continue;int q=(int)(ix>>(2*i)&3),z=(y*w+x)*4;for(int k=0;k<3;k++)o[z+k]=(byte)(q==0?a[k]:q==1?b[k]:q4?(q==2?(2*a[k]+b[k])/3:(a[k]+2*b[k])/3):q==2?(a[k]+b[k])/2:0);o[z+3]=(byte)(!q4&&q==3?0:al[i]);}}
  return o;}
 public static byte[] Ler(byte[] b,int off,int w,int h){int bits=I(b,88),n=bits/8;var o=new byte[w*h*4];bool a=(I(b,80)&1)!=0;for(int i=0;i<w*h;i++){o[i*4]=b[off+i*n+2];o[i*4+1]=b[off+i*n+1];o[i*4+2]=b[off+i*n];o[i*4+3]=n==4&&a?b[off+i*n+3]:(byte)255;}return o;}
 static string Dds(string a,string s){var b=File.ReadAllBytes(a);if(b[0]!='D'||(I(b,80)&4)!=0) return "fora";int h=I(b,12),w=I(b,16),bits=I(b,88),mm=Math.Max(1,I(b,28));if(bits!=24&&bits!=32||I(b,92)!=0xff0000) return "fora";
  var nv=new List<byte[]>();int off=128;int ww=w,hh=h;for(int l=0;l<mm;l++){int t=ww*hh*bits/8;if(off+t>b.Length) return "curto";nv.Add(Ler(b,off,ww,hh));off+=t;ww=Math.Max(1,ww/2);hh=Math.Max(1,hh/2);}
  bool alfa=false;var c0=nv[0];int amin=255,amax=0;for(int i=3;i<c0.Length;i+=4){amin=Math.Min(amin,c0[i]);amax=Math.Max(amax,c0[i]);}alfa=amin<255;
  var o=new MemoryStream();var hd=new byte[128];Array.Copy(b,hd,128);int fl=I(b,8)&~8|0x80000;Array.Copy(BitConverter.GetBytes(fl),0,hd,8,4);int t0=((w+3)/4)*((h+3)/4)*(alfa?16:8);Array.Copy(BitConverter.GetBytes(t0),0,hd,20,4);
  Array.Copy(BitConverter.GetBytes(4),0,hd,80,4);hd[84]=(byte)'D';hd[85]=(byte)'X';hd[86]=(byte)'T';hd[87]=(byte)(alfa?'5':'1');for(int i=88;i<108;i++)hd[i]=0;o.Write(hd,0,128);
  ww=w;hh=h;double pior=99,p95=0;double pa=99;int ma=0;double blc=0,suave=0;
  for(int l=0;l<mm;l++){var e=Codifica(nv[l],ww,hh,alfa);o.Write(e,0,e.Length);if(l==0){var d=Decod(e,0,ww,hh,alfa?"DXT5":"DXT1");double se=0,sw=0,sa=0;var err=new List<double>();var porb=new double[((ww+3)/4)*((hh+3)/4)];
     for(int i=0;i<ww*hh;i++){double wt=nv[0][i*4+3]/255.0,q=0;for(int k=0;k<3;k++){double z=nv[0][i*4+k]-d[i*4+k];q+=z*z;}q/=3;se+=q*wt;sw+=wt;err.Add(Math.Sqrt(q*wt));porb[(i/ww/4)*((ww+3)/4)+i%ww/4]+=q*wt/16;int da=Math.Abs(nv[0][i*4+3]-d[i*4+3]);sa+=da*da;ma=Math.Max(ma,da);}
     pior=10*Math.Log10(255*255/Math.Max(1e-9,se/Math.Max(1,sw)));pa=10*Math.Log10(255*255/Math.Max(1e-9,sa/(ww*hh)));err.Sort();p95=err[(int)(err.Count*0.99)];Array.Sort(porb);blc=Math.Sqrt(porb[(int)(porb.Length*0.999)]);
     // faixas em areas lisas: erro medio onde a origem quase nao varia
     double sv=0;int nvv=0;for(int y=1;y<hh-1;y++)for(int x=1;x<ww-1;x++){int i=(y*ww+x)*4;if(nv[0][i+3]<128)continue;int g=0;for(int k=0;k<3;k++)g=Math.Max(g,Math.Max(Math.Abs(nv[0][i+k]-nv[0][i+k+4]),Math.Abs(nv[0][i+k]-nv[0][i+k+ww*4])));if(g>2)continue;for(int k=0;k<3;k++){int z=nv[0][i+k]-d[i+k];sv+=z*z;nvv++;}}suave=nvv>0?Math.Sqrt(sv/nvv):0;}
    ww=Math.Max(1,ww/2);hh=Math.Max(1,hh/2);}
  var r=o.ToArray();Directory.CreateDirectory(Path.GetDirectoryName(s));File.WriteAllBytes(s,r);var ci=CultureInfo.InvariantCulture;
  return string.Format(ci,"ok|{0}|{1}|{2}|{3}x{4}|{5}|{6:F1}|{7:F1}|{8:F1}|{9:F1}|{10}|{11:F2}",b.Length,r.Length,alfa?"DXT5":"DXT1",w,h,mm,pior,p95,blc,Math.Min(99,pa),ma,suave);}
 // ---------- lado a lado: origem.dds|nova.dds -> png
 static void Png(string l,string dir){var c=l.Split('|');var im=new byte[2][];int w=0,h=0;for(int q=0;q<2;q++){var b=File.ReadAllBytes(c[q]);h=I(b,12);w=I(b,16);im[q]=(I(b,80)&4)!=0?Decod(b,128,w,h,System.Text.Encoding.ASCII.GetString(b,84,4)):Ler(b,128,w,h);}
  bool pilha=w>900;int W=pilha?w:w*2+8,H=pilha?h*2+8:h;using(var bmp=new System.Drawing.Bitmap(W,H,System.Drawing.Imaging.PixelFormat.Format32bppArgb)){var bd=bmp.LockBits(new System.Drawing.Rectangle(0,0,W,H),System.Drawing.Imaging.ImageLockMode.WriteOnly,bmp.PixelFormat);var o=new byte[bd.Stride*H];for(int i=0;i<o.Length;i+=4){o[i]=o[i+1]=255;o[i+2]=255;o[i+3]=255;}
   for(int q=0;q<2;q++)for(int y=0;y<h;y++)for(int x=0;x<w;x++){int p=(y*w+x)*4,X=x+(q==1&&!pilha?w+8:0),Y=y+(q==1&&pilha?h+8:0),z=Y*bd.Stride+X*4;int a=im[q][p+3],f=((x/8+y/8)&1)==0?110:150;for(int k=0;k<3;k++)o[z+2-k]=(byte)((im[q][p+k]*a+f*(255-a))/255);}
   System.Runtime.InteropServices.Marshal.Copy(o,0,bd.Scan0,o.Length);bmp.UnlockBits(bd);bmp.Save(Path.Combine(dir,c[2]),System.Drawing.Imaging.ImageFormat.Png);}}
 static void Main(string[] a){var ls=File.ReadAllLines(a[1]).Where(x=>x.Length>0).ToArray();Directory.CreateDirectory(a[2]);var rs=new string[ls.Length];
  Parallel.For(0,ls.Length,new ParallelOptions{MaxDegreeOfParallelism=Math.Max(1,Environment.ProcessorCount-2)},i=>{try{if(a[0]=="png"){Png(ls[i],a[2]);rs[i]="ok|"+ls[i];return;}var c=ls[i].Split('|');rs[i]=c[1]+"|"+(a[0]=="tga"?Tga(c[0],Path.Combine(a[2],c[1])):Dds(c[0],Path.Combine(a[2],c[1])));}catch(Exception e){rs[i]=ls[i]+"|erro "+e.GetType().Name+" "+e.Message;}});
  File.WriteAllLines(Path.Combine(a[2],"_resultado_"+a[0]+".txt"),rs);Console.WriteLine(rs.Length);}
}
