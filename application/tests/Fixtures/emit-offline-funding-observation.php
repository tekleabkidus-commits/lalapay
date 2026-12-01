<?php

declare(strict_types=1);

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;
use Tests\Fixtures\Funding\OfflineFundingLifecycle;

/** The two grants and the example credentials are isolated test inputs. */
return static function (string $location, string $surface, string $scenario): ?array {
    if (!in_array($surface,['self','agent'],true)) {
        return null;
    }
    $fixture = new OfflineFundingLifecycle($scenario);
    $db = $fixture->db;
    $db->pdo->exec(<<<'SQL'
        PRAGMA query_only=OFF;
        CREATE TABLE public.fixture_funding_sessions (tenant_id INTEGER,tenant_ref TEXT,agent_id INTEGER,agent_ref TEXT,
            realm TEXT,principal TEXT,credential_hash TEXT,grant_key TEXT,request_id INTEGER,selected_ref TEXT);
        PRAGMA query_only=ON;
        SQL);
    foreach (['agent','tenant'] as $realm) {
        $db->store('INSERT INTO public.fixture_funding_sessions VALUES (7,?,?,?,?,?,?,?,?,?)',
            ['DEMO-FUNDING-007',21,'AG-FUNDING-021',$realm,$realm === 'tenant' ? 'local-funding-reader' : 'AG-FUNDING-021',
             hash('sha256','local/east/'.$realm),$realm === 'tenant' ? 'funding_requests.view' : null,41,OfflineFundingLifecycle::REFERENCE]);
    }
    $realm = $surface === 'self' ? 'agent' : 'tenant';
    $credential = hash('sha256','local/'.$location.'/'.$realm);
    return $db->snapshot->run(function (Connection $primary,TenantId $tenant) use ($fixture,$credential,$realm,$location,$surface,$scenario): ?array {
        $rows = $primary->select('SELECT * FROM public.fixture_funding_sessions WHERE tenant_id=? AND credential_hash=? AND realm=? LIMIT 2',
            [$tenant->value,$credential,$realm],false);
        if (count($rows) !== 1) {
            return null;
        }
        $viewer = $rows[0];
        if (($realm === 'tenant' && $viewer->grant_key !== 'funding_requests.view')
            || ($realm === 'agent' && $viewer->principal !== $viewer->agent_ref)) {
            return null;
        }
        $row = $fixture->reader->inspectOnPrimary($primary,$tenant,$viewer->request_id,$fixture->cutoff,$viewer->agent_id);
        if ($row === null || $row->reference !== $viewer->selected_ref) {
            return null;
        }
        $utc = static fn (DateTimeImmutable $date): string => $date->setTimezone(new DateTimeZone('UTC'))->format('Y-m-d\TH:i:s.u\Z');
        return ['source'=>'offline-funding-request-v1','realm'=>$realm,'scope'=>[
            'tenant'=>$viewer->tenant_ref,'agent'=>$viewer->agent_ref,'session'=>'local-'.$location.'-'.$surface.'-funding-'.$scenario,
            'revision'=>1,'asOf'=>$utc($fixture->cutoff),'reference'=>$viewer->selected_ref,
            ...($realm === 'tenant' ? ['staff'=>$viewer->principal] : [])],
            'reference'=>$row->reference,'kind'=>$row->kind,'amount'=>$row->amount,'currency'=>$row->currency,'status'=>$row->status,
            'posted'=>$row->posted,'resubmittable'=>$row->resubmittable,'createdAt'=>$utc($row->createdAt),'updatedAt'=>$utc($row->updatedAt),
            ...($realm === 'tenant' ? ['proof'=>$row->proof,'approval'=>$row->approval,'reviewSlaAt'=>$utc($row->reviewSlaAt)] : [])];
    });
};
